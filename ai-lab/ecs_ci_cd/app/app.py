import boto3
import os
import time
import json
import signal
import sys

# Configure logging
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Environment variables
QUEUE_URL = os.environ.get('QUEUE_URL')
REGION = os.environ.get('AWS_REGION', 'us-east-1')

if not QUEUE_URL:
    logger.error("QUEUE_URL environment variable is not set.")
    sys.exit(1)

sqs = boto3.client('sqs', region_name=REGION)

def process_message(message):
    body = message.get('Body')
    logger.info(f"Processing message: {body}")
    # Simulate processing time
    time.sleep(2)
    logger.info("Message processed successfully.")

def signal_handler(sig, frame):
    logger.info("Shutting down gracefully...")
    sys.exit(0)

signal.signal(signal.SIGTERM, signal_handler)
signal.signal(signal.SIGINT, signal_handler)

def main():
    logger.info(f"Worker started. Polling queue: {QUEUE_URL}")
    while True:
        try:
            # Long polling
            response = sqs.receive_message(
                QueueUrl=QUEUE_URL,
                AttributeNames=['All'],
                MaxNumberOfMessages=1,
                WaitTimeSeconds=20
            )

            messages = response.get('Messages', [])
            if not messages:
                logger.info("No messages in queue. Waiting...")
                continue

            for message in messages:
                process_message(message)
                
                # Delete message after processing
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=message['ReceiptHandle']
                )
                logger.info("Message deleted from queue.")

        except Exception as e:
            logger.error(f"Error polling or processing messages: {e}")
            time.sleep(5)

if __name__ == "__main__":
    main()
