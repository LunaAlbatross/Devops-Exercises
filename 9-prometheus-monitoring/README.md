# Exercise 9 - Prometheus Monitoring and ServiceMonitor Troubleshooting

## Objective

The objective of this exercise is to learn how Prometheus discovers applications running inside a Kubernetes cluster using **ServiceMonitor** resources and how to troubleshoot monitoring failures caused by incorrect Kubernetes Service configurations.

This exercise demonstrates:

- Deploying a Prometheus monitoring stack
- Deploying a metrics-enabled application
- Exposing Prometheus metrics
- Automatically discovering the application using ServiceMonitor
- Simulating a real production monitoring incident
- Troubleshooting and fixing the issue

---

# Architecture

```
                    +----------------------+
                    |     Prometheus       |
                    +----------+-----------+
                               |
                     Watches ServiceMonitors
                               |
                               ▼
                    +----------------------+
                    |   ServiceMonitor     |
                    +----------+-----------+
                               |
                Matches Kubernetes Service
                               |
                               ▼
                    +----------------------+
                    |      Service         |
                    +----------+-----------+
                               |
                    Selects Application Pod
                               |
                               ▼
                    +----------------------+
                    |  Payment Service     |
                    |     Flask App        |
                    +----------+-----------+
                               |
                          /metrics endpoint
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
9-Prometheus-Monitoring
│
├── app
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── k8s
│   ├── namespace.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   └── servicemonitor.yaml
│
└── README.md
```

---

# Step 1 - Create Kind Cluster

```bash
kind create cluster --name monitoring-lab
```

Verify:

```bash
kubectl get nodes
```

Expected:

```
monitoring-lab-control-plane   Ready
```

---

# Step 2 - Create Namespace

namespace.yaml

```yaml
apiVersion: v1
kind: Namespace

metadata:
  name: monitoring
```

Apply

```bash
kubectl apply -f k8s/namespace.yaml
```

---

# Step 3 - Install Prometheus Stack

Add Helm repository

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
```

Update repositories

```bash
helm repo update
```

Install

```bash
helm install prometheus prometheus-community/kube-prometheus-stack \
    --namespace monitoring
```

Verify

```bash
kubectl get pods -n monitoring
```

Expected pods

- Prometheus
- Grafana
- Alertmanager
- kube-state-metrics
- node-exporter
- Prometheus Operator

All should be **Running**.

---

# Step 4 - Create the Application

## requirements.txt

```text
Flask==3.0.3
prometheus-client==0.20.0
```

---

## app.py

```python
from flask import Flask
from prometheus_client import Counter, generate_latest
from prometheus_client import CONTENT_TYPE_LATEST

app = Flask(__name__)

REQUEST_COUNT = Counter(
    "payment_requests_total",
    "Total payment requests"
)

@app.route("/")
def home():
    REQUEST_COUNT.inc()
    return "Payment Service Running"

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

---

## Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

---

# Step 5 - Build Docker Image

```bash
docker build -t payment-service:v1 ./app
```

---

# Step 6 - Load Image into Kind

Check cluster

```bash
kind get clusters
```

Load image

```bash
kind load docker-image payment-service:v1 --name monitoring-lab
```

---

# Step 7 - Deploy Application

## deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment

metadata:
  name: payment-service
  namespace: monitoring
  labels:
    app: payment-service

spec:
  replicas: 1

  selector:
    matchLabels:
      app: payment-service

  template:
    metadata:
      labels:
        app: payment-service

    spec:
      containers:
      - name: payment-service
        image: payment-service:v1
        imagePullPolicy: Never

        ports:
        - containerPort: 5000
          name: metrics
```

---

## service.yaml

```yaml
apiVersion: v1
kind: Service

metadata:
  name: payment-service
  namespace: monitoring
  labels:
    app: payment-service

spec:
  selector:
    app: payment-service

  ports:
  - name: metrics
    port: 5000
    targetPort: 5000
```

---

## servicemonitor.yaml

```yaml
apiVersion: monitoring.coreos.com/v1

kind: ServiceMonitor

metadata:
  name: payment-service
  namespace: monitoring
  labels:
    release: prometheus

spec:
  selector:
    matchLabels:
      app: payment-service

  endpoints:
  - port: metrics
    path: /metrics
    interval: 15s
```

---

Apply

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/servicemonitor.yaml
```

---

# Step 8 - Verify Application

Port-forward

```bash
kubectl port-forward svc/payment-service 5000:5000 -n monitoring
```

Test application

```bash
curl http://localhost:5000/
```

Expected

```
Payment Service Running
```

Generate traffic

```bash
for i in {1..10}; do
    curl http://localhost:5000/
done
```

Check metrics

```bash
curl http://localhost:5000/metrics
```

Expected

```
payment_requests_total 10
```

---

# Step 9 - Verify Prometheus Scraping

Port-forward Prometheus

```bash
kubectl port-forward svc/prometheus-kube-prometheus-prometheus 9090:9090 -n monitoring
```

Open

```
http://localhost:9090
```

Navigate

```
Status
    ↓
Targets
```

Expected

```
payment-service

State

UP
```

This confirms Prometheus is successfully scraping the application.

---

# Simulating a Production Incident

To simulate a monitoring failure, intentionally introduce a configuration mistake.

Open

```
service.yaml
```

Change

```yaml
name: metrics
```

to

```yaml
name: prometheus
```

Apply

```bash
kubectl apply -f k8s/service.yaml
```

Wait approximately 30 seconds.

Refresh Prometheus Targets.

Now the payment-service target will disappear or show **No Targets**.

---

# Root Cause Analysis

The ServiceMonitor configuration still contains

```yaml
port: metrics
```

However, the Service now exposes

```yaml
name: prometheus
```

Prometheus Operator discovers targets using the **port name**, not the port number.

Because the ServiceMonitor searches for a port named **metrics**, it cannot locate any matching endpoint.

Result:

- Prometheus cannot scrape metrics.
- Target disappears.
- Grafana dashboards display **No Data**.
- Alerts may begin firing.

---

# Troubleshooting Steps

Check ServiceMonitor

```bash
kubectl describe servicemonitor payment-service -n monitoring
```

Check Service

```bash
kubectl describe svc payment-service -n monitoring
```

Compare

ServiceMonitor

```yaml
port: metrics
```

Service

```yaml
name: prometheus
```

Mismatch identified.

---

# Fix

Restore

```yaml
name: metrics
```

Apply

```bash
kubectl apply -f k8s/service.yaml
```

Within approximately 30 seconds the target returns to

```
UP
```

---

# Key Learning Outcomes

After completing this exercise, you should understand:

- Prometheus Operator architecture
- ServiceMonitor resources
- Kubernetes Service discovery
- How Prometheus discovers applications
- Why Service port names matter
- How to troubleshoot missing Prometheus targets
- Basic observability troubleshooting workflow

---

# Troubleshooting Commands

List pods

```bash
kubectl get pods -n monitoring
```

List services

```bash
kubectl get svc -n monitoring
```

List ServiceMonitors

```bash
kubectl get servicemonitor -n monitoring
```

Describe ServiceMonitor

```bash
kubectl describe servicemonitor payment-service -n monitoring
```

Describe Service

```bash
kubectl describe svc payment-service -n monitoring
```

View Prometheus targets

```
http://localhost:9090/targets
```

View metrics endpoint

```bash
curl http://localhost:5000/metrics
```

---

# Conclusion

This exercise demonstrates how Prometheus discovers Kubernetes workloads using **ServiceMonitor** resources and highlights a common production issue caused by mismatched Service port names. Even when an application and its `/metrics` endpoint are healthy, Prometheus will fail to scrape metrics if the ServiceMonitor references a port name that does not exist on the Service. By intentionally introducing and resolving this misconfiguration, the exercise reinforces systematic troubleshooting and a solid understanding of the Prometheus Operator discovery process.
