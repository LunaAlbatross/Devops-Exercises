# Exercise 17 - IAM Roles for Service Accounts (IRSA)

## Objective

Configure IAM Roles for Service Accounts (IRSA) in Amazon EKS and verify that a Kubernetes pod can access AWS services without using AWS access keys.

## Architecture

Pod → ServiceAccount → IAM Role → AWS STS

## Steps Performed

### 1. Created EKS Cluster

```bash
eksctl create cluster -f eks-cluster.yaml
```

### 2. Associated OIDC Provider

```bash
eksctl utils associate-iam-oidc-provider \
  --cluster devops-lab \
  --region us-east-1 \
  --approve
```

### 3. Created IAM Policy

Policy Name:

```text
SecretsReadPolicy
```

Permissions:

```json
{
  "Effect": "Allow",
  "Action": [
    "secretsmanager:GetSecretValue"
  ],
  "Resource": "*"
}
```

### 4. Created IAM Service Account

```bash
eksctl create iamserviceaccount \
  --cluster devops-lab \
  --region us-east-1 \
  --namespace default \
  --name secrets-reader \
  --attach-policy-arn <POLICY_ARN> \
  --approve
```

### 5. Deployed Test Pod

```yaml
apiVersion: v1
kind: Pod

metadata:
  name: aws-test

spec:
  serviceAccountName: secrets-reader

  containers:
  - name: aws-cli
    image: amazon/aws-cli:latest
    command:
      - sleep
      - "3600"
```

### 6. Verified IRSA

```bash
kubectl exec -it aws-test -- sh

aws sts get-caller-identity
```

Output confirmed that the pod assumed the IAM role using temporary AWS credentials.

## Key Learning Outcomes

* Understanding OIDC Provider in EKS
* Creating IAM Policies
* Creating IAM Service Accounts
* Configuring IRSA
* Using AWS STS to verify role assumption
* Eliminating hardcoded AWS credentials from applications

## Troubleshooting Encountered

### Pod Stuck in Pending

Error:

```text
0/2 nodes are available: Too many pods
```

Cause:

* EKS worker nodes were `t3.micro`
* Maximum pod limit reached on both nodes

Resolution:

```bash
kubectl scale deployment metrics-server \
--replicas=1 \
-n kube-system
```

After freeing a pod slot, the test pod successfully started.

## Result

Successfully implemented and verified IRSA in Amazon EKS using a Kubernetes Service Account and IAM Role without storing AWS access keys inside the pod.

