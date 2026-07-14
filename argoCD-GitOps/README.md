# ArgoCD GitOps Demo

## Overview

This project demonstrates a GitOps workflow using ArgoCD and Kubernetes.

ArgoCD continuously monitors the Git repository and synchronizes the Kubernetes cluster with the desired state defined in Git.

## Architecture

GitHub Repository → ArgoCD → Kubernetes Cluster

## Components

* Namespace
* Deployment
* Service
* ArgoCD Application

## GitOps Workflow

1. Developer updates Kubernetes manifests.
2. Changes are pushed to GitHub.
3. ArgoCD detects repository changes.
4. ArgoCD synchronizes the cluster.
5. Kubernetes resources are updated automatically.

## Self-Healing

If a deployment is modified manually using kubectl, ArgoCD detects the drift and restores the configuration defined in Git.

## Learning Outcomes

* GitOps Principles
* ArgoCD Applications
* Continuous Delivery
* Desired State Management
* Self-Healing Infrastructure
* Kubernetes Deployments and Services

