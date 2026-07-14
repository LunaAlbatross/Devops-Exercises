# Exercise 6 - Kubernetes ConfigMaps & Secrets

## Objective

The objective of this exercise is to learn how Kubernetes manages application configuration and sensitive information using **ConfigMaps** and **Secrets**.

This exercise demonstrates:

- Deploying an application using Kubernetes
- Creating and using ConfigMaps
- Creating and using Secrets
- Injecting configuration as environment variables
- Updating application configuration without rebuilding the Docker image
- Understanding how configuration changes propagate to running Pods

---

# Architecture

```
                +----------------------+
                |      ConfigMap       |
                | APP_NAME             |
                | ENVIRONMENT          |
                +----------+-----------+
                           |
                           |
                +----------v-----------+
                |    Payment Service   |
                |      Flask App       |
                +----------+-----------+
                           ^
                           |
                +----------+-----------+
                |        Secret        |
                | DB_PASSWORD          |
                +----------------------+
```

---

# Prerequisites

- Docker
- Kind
- kubectl

Verify installation:

```bash
docker --version
kind --version
kubectl version --client
```

---

# Project Structure

```
6-configmap-secrets
│
├── app
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── k8s
│   ├── configmap.yaml
│   ├── secret.yaml
│   ├── deployment.yaml
│   └── service.yaml
│
└── README.md
```

---

# Step 1 - Create Kind Cluster

```bash
kind create cluster --name configmap-lab
```

Verify:

```bash
kubectl get nodes
```

Expected:

```
configmap-lab-control-plane   Ready
```

---

# Step 2 - Build Application Image

```bash
docker build -t payment-config:v1 ./app
```

---

# Step 3 - Load Image into Kind

Check cluster:

```bash
kind get clusters
```

Load image:

```bash
kind load docker-image payment-config:v1 --name configmap-lab
```

---

# Step 4 - Create ConfigMap

Apply:

```bash
kubectl apply -f k8s/configmap.yaml
```

Verify:

```bash
kubectl describe configmap payment-config
```

Expected:

```
APP_NAME=Payment Service
ENVIRONMENT=Development
```

---

# Step 5 - Create Secret

Apply:

```bash
kubectl apply -f k8s/secret.yaml
```

Verify:

```bash
kubectl describe secret payment-secret
```

View encoded Secret:

```bash
kubectl get secret payment-secret -o yaml
```

Decode:

```bash
echo <base64-value> | base64 -d
```

---

# Step 6 - Deploy Application

Apply:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Verify:

```bash
kubectl get pods
kubectl get svc
```

All resources should be **Running**.

---

# Step 7 - Verify Environment Variables

Connect to the Pod:

```bash
kubectl exec -it <pod-name> -- sh
```

Check ConfigMap values:

```bash
env | grep APP
env | grep ENV
```

Check Secret:

```bash
env | grep DB
```

Exit:

```bash
exit
```

---

# Step 8 - Access the Application

Port-forward:

```bash
kubectl port-forward svc/payment-service 5000:5000
```

Open:

```
http://localhost:5000
```

Expected output:

```
Payment Service

Application: Payment Service
Environment: Development
Database Password: SuperSecret123
```

---

# Step 9 - Update Configuration

Edit:

```
k8s/configmap.yaml
```

Change:

```yaml
ENVIRONMENT: Development
```

to

```yaml
ENVIRONMENT: Production
```

Apply:

```bash
kubectl apply -f k8s/configmap.yaml
```

Restart Deployment:

```bash
kubectl rollout restart deployment payment-service
```

Verify:

```bash
curl http://localhost:5000
```

Expected:

```
Environment: Production
```

---

# Key Learning Outcomes

After completing this exercise, you should understand:

- Difference between ConfigMaps and Secrets
- How Kubernetes injects environment variables
- How applications consume ConfigMaps and Secrets
- Why Secrets are Base64 encoded
- Why updating a ConfigMap does not automatically update running Pods
- How Deployment restarts apply configuration changes

---

# Troubleshooting Commands

List Pods

```bash
kubectl get pods
```

Describe ConfigMap

```bash
kubectl describe configmap payment-config
```

Describe Secret

```bash
kubectl describe secret payment-secret
```

View Secret

```bash
kubectl get secret payment-secret -o yaml
```

Restart Deployment

```bash
kubectl rollout restart deployment payment-service
```

Check Rollout Status

```bash
kubectl rollout status deployment payment-service
```

View Environment Variables

```bash
kubectl exec -it <pod-name> -- env
```

---

# Conclusion

This exercise demonstrates how Kubernetes separates application configuration from application code using **ConfigMaps** and **Secrets**. By updating the ConfigMap and restarting the Deployment, the application successfully loaded the new configuration without rebuilding the Docker image, illustrating a common production workflow for managing configuration changes.
