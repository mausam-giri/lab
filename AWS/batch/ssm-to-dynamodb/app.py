import os
import uuid

import boto3

ssm = boto3.client("ssm")
ddb = boto3.resource("dynamodb")

env = ssm.get_parameter(Name="/batch/config/environment")["Parameter"]["Value"]

table = ddb.Table("batch-results")

table.put_item(
    Item={"id": str(uuid.uuid4()), "type": "daily-report", "environment": env}
)

print("Report generated")
