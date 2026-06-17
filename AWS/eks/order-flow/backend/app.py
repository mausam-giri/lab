import json
import os

import boto3
import psycopg
from flask import Flask, jsonify, request

app = Flask(__name__)

db_conn = None


def get_db_connection():
    global db_conn

    if db_conn is not None:
        return db_conn

    region = os.environ["AWS_REGION"]
    secret_arn = os.environ["DB_SECRET_ARN"]

    client = boto3.client(
        "secretsmanager",
        region_name=region
    )

    secret_response = client.get_secret_value(
        SecretId=secret_arn
    )

    secret = json.loads(
        secret_response["SecretString"]
    )

    db_conn = psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        user=secret["username"],
        password=secret["password"],
        dbname=os.environ["DB_NAME"]
    )

    return db_conn


def send_order_event(order_id):
    sqs = boto3.client("sqs")

    sqs.send_message(
        QueueUrl=os.environ["SQS_QUEUE_URL"],
        MessageBody=json.dumps({
            "order_id": order_id
        })
    )

def initialize_database():
    conn = get_db_connection()

    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id SERIAL PRIMARY KEY,
                order_id VARCHAR(50) UNIQUE NOT NULL,
                status VARCHAR(50) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

    conn.commit()


@app.route("/health")
def health():
    try:
        conn = get_db_connection()

        with conn.cursor() as cur:
            cur.execute("SELECT 1")

        return jsonify({
            "status": "healthy",
            "database": "connected"
        })

    except Exception as e:
        return jsonify({
            "status": "unhealthy",
            "error": str(e)
        }), 500


@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()

    order_id = data.get("order_id")

    if not order_id:
        return jsonify({
            "error": "order_id is required"
        }), 400

    conn = get_db_connection()

    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO orders
            (order_id, status)
            VALUES (%s, %s)
            RETURNING id
            """,
            (
                order_id,
                "CREATED"
            )
        )

        row_id = cur.fetchone()[0]

    conn.commit()
    send_order_event(order_id)

    return jsonify({
        "id": row_id,
        "order_id": order_id,
        "status": "CREATED"
    }), 201


@app.route("/orders")
def get_orders():
    conn = get_db_connection()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT
                id,
                order_id,
                status,
                created_at
            FROM orders
            ORDER BY id DESC
        """)

        rows = cur.fetchall()

    return jsonify([
        {
            "id": row[0],
            "order_id": row[1],
            "status": row[2],
            "created_at": str(row[3])
        }
        for row in rows
    ])


initialize_database()