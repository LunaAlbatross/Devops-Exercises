# Exercise 8 - Egress Restriction Incident

## Objective

Deploy a Flask application on Amazon EKS and understand how outbound (egress) traffic works. Simulate an egress connectivity issue and learn how to troubleshoot it.

---

## Tech Stack

- Amazon EKS
- Docker
- Amazon ECR
- Kubernetes
- Flask
- AWS CLI
- kubectl

---

## Project Structure

```
8-egress-restriction/
├── app/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
└── README.md
```

---

## Steps Performed

- Created an Amazon EKS cluster.
- Verified cluster connectivity using kubectl.
- Built the Flask Docker image.
- Created an Amazon ECR repository.
- Tagged and pushed the Docker image to ECR.
- Created Kubernetes Deployment and Service manifests.
- Deployed the application to EKS.
- Exposed the application using port forwarding.
- Verified application accessibility.
- Updated the application and performed a rolling deployment.

---

## Understanding the Incident

The application running inside the Kubernetes Pod needs outbound access to external AWS services.

Normal communication flow:

```
User
   │
   ▼
Flask Application
   │
   ▼
Kubernetes Pod
   │
   ▼
Worker Node
   │
   ▼
VPC Networking
   │
   ▼
AWS Service (DynamoDB)
```

If outbound traffic is blocked due to Security Groups, Network Policies, Route Tables, or NAT Gateway issues, the application cannot communicate with external services even though the Pod itself is healthy.

---

## Troubleshooting Approach

- Verify Pod status.
- Check application logs.
- Test outbound connectivity from inside the Pod.
- Verify Security Group egress rules.
- Check Network Policies.
- Verify Route Tables and NAT Gateway.
- Restore outbound connectivity.

---

## Commands Used

```bash
docker build -t egress-demo:v1 ./app

docker tag egress-demo:v1 <ECR_URI>:v1

docker push <ECR_URI>:v1

kubectl apply -f k8s/

kubectl get pods

kubectl get svc

kubectl port-forward svc/payment-service 5000:5000

kubectl logs <pod-name>

kubectl exec -it <pod-name> -- sh
```

---
