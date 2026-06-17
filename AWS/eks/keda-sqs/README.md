# KEDA SQS Scaling with EKS Pod Identity

This project demonstrates KEDA scaling for an SQS consumer using AWS EKS Pod Identity.

## Troubleshooting: AWS Authentication Error

### Issue
KEDA operator logs showed the following error:
`"error": "operation error SQS: GetQueueAttributes, get identity: get credentials: failed to refresh cached credentials, ... no EC2 IMDS role found"`

This happened because KEDA was configured to use standard IAM Roles for Service Accounts (IRSA) while the cluster was using EKS Pod Identity.

### The "AssumeRole" Pattern (Best Practice)
For security, we keep permissions separate. The `keda-operator` has its own identity, and it assumes the `sqs-keda-pod` role to check SQS metrics.

#### 1. Target Role Trust Policy (`sqs-keda-pod`)
The role KEDA is assuming MUST trust the EKS Pod Identity service. Ensure the Trust Relationship for `arn:aws:iam::258109618781:role/sqs-keda-pod` is:
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": { "Service": "pods.eks.amazonaws.com" },
            "Action": ["sts:AssumeRole", "sts:TagSession"]
        }
    ]
}
```

#### 2. Operator Permissions
The IAM role associated with the `keda-operator` pod must have permission to assume the target role:
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "sts:AssumeRole",
            "Resource": "arn:aws:iam::258109618781:role/sqs-keda-pod"
        }
    ]
}
```

### Configuration Changes
1.  **TriggerAuthentication**: Use `provider: aws-eks` and specify the `roleArn` to assume.
2.  **ScaledObject**: Use `identityOwner: operator` so KEDA uses the operator's pod identity to perform the `AssumeRole` call.


## Deployment
Apply the configurations:
```bash
kubectl apply -f service-account.yaml
kubectl apply -f trigger-auth.yaml
kubectl apply -f scaledobject-sqs.yaml
kubectl apply -f sqs-consumer-deploy.yaml
```

## Verification
Check the status of the ScaledObject:
```bash
kubectl get scaledobject sqsconsumer-hpa -n keda-sqs-guidance
```
The `READY` column should be `True`.
