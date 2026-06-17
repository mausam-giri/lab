# app.py (HardCoded)

from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "orderflow-api"
    })

@app.route("/orders")
def orders():
    return jsonify([
        {
            "id": "ord-001",
            "status": "CREATED"
        }
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)