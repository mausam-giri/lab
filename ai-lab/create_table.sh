#!/bin/bash

TABLE_NAME="my-test-table"
REGION="us-east-1" # Can be overridden by AWS_DEFAULT_REGION

echo "Creating DynamoDB table: $TABLE_NAME..."

aws dynamodb create-table \
    --table-name "$TABLE_NAME" \
    --attribute-definitions AttributeName=id,AttributeType=S \
    --key-schema AttributeName=id,KeyType=HASH \
    --billing-mode PAY_PER_REQUEST \
    --region "$REGION"

echo "Waiting for table to become ACTIVE..."
aws dynamodb wait table-exists \
    --table-name "$TABLE_NAME" \
    --region "$REGION"

echo "Enabling TTL on attribute 'expired_at'..."
aws dynamodb update-time-to-live \
    --table-name "$TABLE_NAME" \
    --time-to-live-specification "Enabled=true,AttributeName=expired_at" \
    --region "$REGION"

echo "Done!"
