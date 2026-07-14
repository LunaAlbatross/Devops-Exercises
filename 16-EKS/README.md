# Exercise 16 - EKS Platform Setup

## Objective

Build a basic Amazon EKS platform and deploy workloads.

## Components Created

* Amazon EKS Cluster
* Managed Node Group
* Metrics Server
* Development Namespace
* Production Namespace

## Verification

### Nodes

```bash
kubectl get nodes
```

### Namespaces

```bash
kubectl get ns
```

### Metrics

```bash
kubectl top nodes
```

### Deployments

```bash
kubectl get deployments -A
```

## Learning Outcomes

* EKS Cluster Creation using eksctl
* Kubernetes Namespaces
* Deployments and Pods
* Metrics Server
* Node Resource Constraints
* Pod Scheduling

## Notes

The cluster was deployed using t3.micro worker nodes. During testing, application pods entered the Pending state due to resource constraints, demonstrating Kubernetes scheduling behavior and the importance of capacity planning.

