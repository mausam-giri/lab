import json
import os
import uuid

import boto3

sqs = boto3.client("sqs")
sns = boto3.client("sns")
dynamodb = boto3.resource("dynamodb")

table = dynamodb.Table("orderflow-events")

QUEUE_URL = os.environ["QUEUE_URL"]
TOPIC_ARN = os.environ["TOPIC_ARN"]

while True:

    response = sqs.receive_message(
        QueueUrl=QUEUE_URL,
        MaxNumberOfMessages=1,
        WaitTimeSeconds=20
    )

    messages = response.get("Messages", [])

    for message in messages:

        body = json.loads(
            message["Body"]
        )

        order_id = body["order_id"]

        sns.publish(
            TopicArn=TOPIC_ARN,
            Message=f"Order {order_id} processed"
        )

        table.put_item(
            Item={
                "eventId": str(uuid.uuid4()),
                "orderId": order_id,
                "status": "PROCESSED"
            }
        )

        sqs.delete_message(
            QueueUrl=QUEUE_URL,
            ReceiptHandle=message["ReceiptHandle"]
        )