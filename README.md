# 🚀 DevOps & Cloud Computing Exercises

A consolidated collection of hands-on DevOps and Cloud Computing exercises covering Kubernetes, AWS, Helm, ArgoCD, CI/CD, monitoring, and more.

---

## 📂 Repository Structure

| # | Folder | Topic | Description |
|---|--------|-------|-------------|
| 3 | [3-argocd-outofsync-incident](./3-argocd-outofsync-incident) | ArgoCD Out-of-Sync | Troubleshoot ArgoCD out-of-sync incidents |
| 4 | [4-external-secret-failure](./4-external-secret-failure) | External Secrets | Debug external secret failures in Kubernetes |
| 5 | [5-Helm-upgrade-failure](./5-Helm-upgrade-failure) | Helm Upgrade & Rollback | Understand Helm upgrades, release history, and rollback |
| 6 | [6-configmap-secrets](./6-configmap-secrets) | ConfigMaps & Secrets | Manage application configuration and sensitive data in K8s |
| 7 | [7-kubernetes-volume](./7-kubernetes-volume) | Persistent Volumes | Work with Persistent Volumes (PV) and Persistent Volume Claims (PVC) |
| 8 | [8-egress-restriction](./8-egress-restriction) | Egress Restriction | Deploy on EKS and troubleshoot outbound traffic issues |
| 9 | [9-prometheus-monitoring](./9-prometheus-monitoring) | Prometheus Monitoring | ServiceMonitor configuration and monitoring troubleshooting |
| 11 | [11-crashloop](./11-crashloop) | CrashLoopBackOff | Troubleshoot CrashLoopBackOff scenarios in Kubernetes |
| 16 | [16-EKS](./16-EKS) | EKS Platform Setup | Build a basic Amazon EKS platform and deploy workloads |
| — | [IRSA](./IRSA) | IAM Roles for Service Accounts | Configure IRSA in EKS for secure AWS service access |
| — | [s3-backup](./s3-backup) | S3 Backup & Restore | Create a backup and restore solution using Amazon S3 |
| — | [Helm-Chart](./Helm-Chart) | Helm Chart | Custom Helm chart with multi-environment values |
| — | [factorial-ci-pipeline](./factorial-ci-pipeline) | CI/CD Pipeline | CI pipeline for a factorial application |
| — | [argoCD-GitOps](./argoCD-GitOps) | ArgoCD GitOps | GitOps workflow using ArgoCD and Kubernetes |
| — | [eks-production-platform-demo](./eks-production-platform-demo) | EKS Production Platform | Production-style K8s platform with GitOps, ArgoCD, ESO, ALB Controller, IRSA |
| — | [observability-platform](./observability-platform) | Observability Platform | Flask app on EKS with a complete observability stack |

---

## 🛠️ Technologies Covered

- **Container Orchestration:** Kubernetes, Amazon EKS
- **Package Management:** Helm
- **GitOps:** ArgoCD
- **CI/CD:** GitHub Actions
- **Monitoring & Observability:** Prometheus, ServiceMonitor
- **Cloud (AWS):** EKS, S3, IAM (IRSA), ALB Controller, External Secrets Operator
- **Security:** ConfigMaps, Secrets, Network Policies (Egress)

---

## 📖 How to Use

Each folder is a self-contained exercise with its own `README.md` (where available) containing:
- Objective and learning goals
- Step-by-step instructions
- Kubernetes manifests, Helm charts, and application code
- Troubleshooting scenarios and solutions

Navigate into any exercise folder and follow the instructions in its README to get started.

---

## 📝 License

These exercises are for educational purposes.
