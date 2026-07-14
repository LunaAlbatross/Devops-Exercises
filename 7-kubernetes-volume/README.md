# Exercise 7 - Kubernetes Persistent Volumes and Persistent Volume Claims

## Objective

The objective of this exercise is to learn how Kubernetes provides persistent storage for applications using **Persistent Volumes (PV)** and **Persistent Volume Claims (PVC)**.

This exercise demonstrates:

- Deploying a stateful application in Kubernetes
- Creating a Persistent Volume
- Creating a Persistent Volume Claim
- Mounting storage inside a Pod
- Persisting application data across Pod recreation
- Understanding the relationship between Pods, PVCs and PVs

---

# Architecture

```
                    +----------------------+
                    |   Payment Service    |
                    |      Flask App       |
                    +----------+-----------+
                               |
                     Writes transaction data
                               |
                               ▼
                    +----------------------+
                    |   PersistentVolume   |
                    |        Claim         |
                    +----------+-----------+
                               |
                      Binds to Persistent
                            Volume
                               |
                               ▼
                    +----------------------+
                    |   PersistentVolume   |
                    |     hostPath Disk    |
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
7-Kubernetes-Volumes
│
├── app
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── k8s
│   ├── pv.yaml
│   ├── pvc.yaml
│   ├── deployment.yaml
│   └── service.yaml
│
└── README.md
```

---

# Step 1 - Create Kind Cluster

```bash
kind create cluster --name volume-lab
```

Verify:

```bash
kubectl get nodes
```

Expected:

```
volume-lab-control-plane   Ready
```

---

# Step 2 - Create the Application

## requirements.txt

```text
Flask==3.0.3
```

---

## app.py

The Flask application stores transaction data inside:

```
/data/transactions.txt
```

Endpoints:

```
GET  /
```

Displays the total number of stored transactions.

```
GET  /pay
```

Creates a new transaction by incrementing the counter.

---

## Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python","app.py"]
```

---

# Step 3 - Build Docker Image

```bash
docker build -t payment-volume:v1 ./app
```

---

# Step 4 - Load Image into Kind

Verify cluster

```bash
kind get clusters
```

Load image

```bash
kind load docker-image payment-volume:v1 --name volume-lab
```

---

# Step 5 - Create Persistent Volume

## pv.yaml

```yaml
apiVersion: v1
kind: PersistentVolume

metadata:
  name: payment-pv

spec:
  storageClassName: manual

  capacity:
    storage: 1Gi

  accessModes:
    - ReadWriteOnce

  hostPath:
    path: /mnt/payment-data
```

Apply

```bash
kubectl apply -f k8s/pv.yaml
```

---

# Step 6 - Create Persistent Volume Claim

## pvc.yaml

```yaml
apiVersion: v1
kind: PersistentVolumeClaim

metadata:
  name: payment-pvc

spec:
  storageClassName: manual

  accessModes:
    - ReadWriteOnce

  resources:
    requests:
      storage: 1Gi
```

Apply

```bash
kubectl apply -f k8s/pvc.yaml
```

Verify

```bash
kubectl get pv,pvc
```

Expected

```
payment-pv     Bound
payment-pvc    Bound
```

---

# Step 7 - Deploy Application

The Deployment mounts the PVC at:

```
/data
```

using

```yaml
volumeMounts:
```

and

```yaml
persistentVolumeClaim:
```

Apply

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

---

# Step 8 - Verify Application

Port-forward

```bash
kubectl port-forward svc/payment-service 5000:5000
```

Open

```
http://localhost:5000
```

Expected

```
Transactions Stored: 0
```

Create transactions

```bash
curl http://localhost:5000/pay
curl http://localhost:5000/pay
curl http://localhost:5000/pay
```

Verify

```bash
curl http://localhost:5000
```

Expected

```
Transactions Stored: 3
```

---

# Step 9 - Verify Persistent Storage

Delete the running Pod.

```bash
kubectl delete pod <pod-name>
```

Wait for Kubernetes to recreate the Pod.

Verify again.

```bash
curl http://localhost:5000
```

Expected

```
Transactions Stored: 3
```

The transaction data remains available because it is stored inside the Persistent Volume instead of the container filesystem.

---

# Troubleshooting Commands

List Pods

```bash
kubectl get pods
```

List Persistent Volumes

```bash
kubectl get pv
```

List Persistent Volume Claims

```bash
kubectl get pvc
```

Describe Persistent Volume

```bash
kubectl describe pv payment-pv
```

Describe Persistent Volume Claim

```bash
kubectl describe pvc payment-pvc
```

Verify mounted storage

```bash
kubectl exec -it <pod-name> -- sh
```

Inside the container

```bash
ls /data
cat /data/transactions.txt
```

---

# Conclusion

This exercise demonstrates how Kubernetes provides persistent storage using **Persistent Volumes (PV)** and **Persistent Volume Claims (PVC)**. By mounting persistent storage into the application container, transaction data remained available even after deleting and recreating the Pod, illustrating how stateful applications can safely store data independently of container lifecycles.
