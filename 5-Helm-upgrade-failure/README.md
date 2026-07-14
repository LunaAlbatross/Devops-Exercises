# Exercise 5 - Helm Upgrade Failure and Rollback

## Objective

The objective of this exercise is to understand how Helm manages Kubernetes application deployments, performs application upgrades, maintains release history, and restores previous stable versions using Helm Rollback.

This exercise demonstrates:

- Creating a Helm chart
- Deploying an application using Helm
- Performing an application upgrade
- Simulating a failed deployment
- Investigating deployment failures
- Rolling back to a previous stable release

---

# Architecture

```
                Helm Chart
                     │
             helm install / upgrade
                     │
                     ▼
               Kubernetes Deployment
                     │
               ReplicaSet
                     │
                     ▼
               Payment Service Pod
                     │
              Flask Application
```

---

# Prerequisites

- Docker
- Kind
- kubectl
- Helm

Verify installation:

```bash
docker --version
kind --version
kubectl version --client
helm version
```

---

# Project Structure

```
5-Helm-upgrade-failure
│
├── app
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── helm
│   └── payment-service
│
└── README.md
```

---

# Step 1 - Create Kind Cluster

```bash
kind create cluster --name helm-lab
```

---

# Step 2 - Build Application Image

Build the first version of the application.

```bash
docker build -t payment-service:v1 ./app
```

Load it into Kind.

```bash
kind load docker-image payment-service:v1 --name helm-lab
```

---

# Step 3 - Create Helm Chart

Generate a Helm chart.

```bash
helm create payment-service
```

Update **values.yaml** to use the local image.

```yaml
image:
  repository: payment-service
  tag: "v1"
  pullPolicy: Never
```

Also change the service port to **5000**.

---

# Step 4 - Install the Application

Install the Helm chart.

```bash
helm install payment payment-service
```

Verify:

```bash
kubectl get pods
```

Port-forward the service.

```bash
kubectl port-forward svc/payment-payment-service 5000:5000
```

Test the application.

```bash
curl http://localhost:5000
```

Expected:

```
Payment Service Version 1
```

---

# Step 5 - Simulate a Failed Upgrade

Modify the application by introducing a bug.

Example:

```python
return undefined_variable
```

Build the new image.

```bash
docker build -t payment-service:v2 ./app
```

Load it into Kind.

```bash
kind load docker-image payment-service:v2 --name helm-lab
```

Update **values.yaml**.

```yaml
tag: "v2"
```

Upgrade the release.

```bash
helm upgrade payment payment-service
```

---

# Observing the Failure

Check the pods.

```bash
kubectl get pods
```

Expected:

```
Running

CrashLoopBackOff
```

The new application crashes while the previous version continues serving user traffic.

---

# Root Cause Analysis

Inspect the failing pod.

```bash
kubectl logs <pod-name>
```

The logs show a Python exception caused by the intentional bug.

Since the new pod never becomes healthy, Kubernetes keeps the previous ReplicaSet running to avoid downtime.

---

# Helm History

View the release history.

```bash
helm history payment
```

Every installation, upgrade and rollback creates a new revision.

---

# Rollback

Restore the previous stable release.

```bash
helm rollback payment 2
```

Verify:

```bash
kubectl get pods
```

Test the application.

```bash
curl http://localhost:5000
```

Expected:

```
Payment Service Version 1
```

---


# Conclusion

This exercise demonstrates how Helm simplifies Kubernetes application deployment and version management. By deploying an application, introducing a faulty upgrade, analyzing the resulting CrashLoopBackOff, and restoring the previous stable release using Helm Rollback, the exercise highlights a common production recovery workflow and the importance of maintaining deployment history for rapid incident response.
