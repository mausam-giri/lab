# Private Event-Driven ECS Worker Pipeline

This project sets up a strictly private, event-driven ECS Fargate worker pipeline.

## Architecture
- **Networking:** VPC with private subnets only. No NAT Gateway. Interface VPC Endpoints for SQS, ECR, CloudWatch Logs, and S3 (Gateway).
- **Ingestion:** API Gateway REST API with direct AWS Service Integration to SQS.
- **Compute:** ECS Fargate Service running a Python worker.
- **Autoscaling:** Application Auto Scaling based on SQS queue backlog per task.
- **CI/CD:** AWS CodePipeline (Source: CodeCommit, Build: CodeBuild, Deploy: ECS).

## Directory Structure
- `app/`: Python worker application and Dockerfile.
- `infrastructure/`: CloudFormation templates for layered deployment.
- `buildspec.yml`: Build instructions for AWS CodeBuild.

## Prerequisites
- AWS CLI configured with appropriate permissions.
- Git installed and configured with AWS CodeCommit credentials.

## Deployment Steps

### 1. Networking Stack
Creates the VPC and VPC Endpoints.
```bash
aws cloudformation create-stack --stack-name ecs-worker-network \
  --template-body file://infrastructure/01-network.yaml
```

### 2. SQS & API Gateway Stack
Creates the queue and the entry point API.
```bash
aws cloudformation create-stack --stack-name ecs-worker-sqs \
  --template-body file://infrastructure/02-sqs-apigw.yaml \
  --capabilities CAPABILITY_IAM
```

### 3. ECS Stack
Creates the cluster, ECR repo, and Fargate service.
```bash
aws cloudformation create-stack --stack-name ecs-worker-compute \
  --template-body file://infrastructure/03-ecs.yaml \
  --parameters ParameterKey=NetworkStackName,ParameterValue=ecs-worker-network \
               ParameterKey=SqsStackName,ParameterValue=ecs-worker-sqs \
  --capabilities CAPABILITY_IAM
```

### 4. CI/CD Pipeline Stack
Creates the CodeCommit repo and CodePipeline.
```bash
aws cloudformation create-stack --stack-name ecs-worker-pipeline \
  --template-body file://infrastructure/04-pipeline.yaml \
  --parameters ParameterKey=EcsStackName,ParameterValue=ecs-worker-compute \
  --capabilities CAPABILITY_IAM
```

## How to Initialize the Pipeline
1. Clone the newly created CodeCommit repository.
2. Copy all files from this `ecs_ci_cd` folder into the repository.
3. Commit and push to the `main` branch.
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

## Testing the Pipeline
1. Get the API Gateway endpoint from the SQS stack outputs.
2. Send a POST request:
   ```bash
   curl -X POST -H "Content-Type: application/json" -d '{"task": "process-data"}' <API_ENDPOINT>
   ```
3. Monitor the ECS logs in CloudWatch to see the worker processing the message.
4. To test autoscaling, send a large burst of messages and observe the Service `DesiredCount` increasing.

## Cleanup
Delete the stacks in reverse order:
1. `ecs-worker-pipeline`
2. `ecs-worker-compute`
3. `ecs-worker-sqs`
4. `ecs-worker-network`
