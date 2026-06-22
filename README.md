

This directory contains the root cause analysis, simulation artifacts, and resolution steps for the **External Secrets Operator (ESO)** application startup failure.

---

## 🛠️ System Architecture Diagram



The External Secrets Operator acts as a secure courier. It authenticates against **AWS Secrets Manager**, retrieves the encrypted data, and dynamically spins up a native Kubernetes `Secret` inside the cluster. The backend application pod reads this local secret directly to fetch its database password (`DB_PASSWORD`).

---

##  The 3 Pillars of Failure (Root Causes)

During investigation, three simultaneous defects were identified across the pipeline:

1. **Kubernetes Issue (Broken ServiceAccount):**
   The `SecretStore` used an unauthenticated service account (`broken-operator-sa`) lacking an IAM role connection. This caused the error: `SecretStore "aws-secretsmanager-store" is not ready`.
2. **AWS IAM Issue (Missing Permissions):**
   No IAM Policy existed allowing the operator to run `secretsmanager:GetSecretValue`, resulting in an `AccessDeniedException`.
3. **Secret Data Issue (Key Name Mismatch):**
   The `ExternalSecret` manifest was misconfigured to request a remote key called `wrong-db-password`, which did not match the actual live AWS secret asset (`customer-db-password`).

---

## 🛠️ Step-by-Step Resolution Sequence

### Step 1: Establish the Identity Bridge (IRSA)
We used `eksctl` to provision a secure **IAM Role for Service Accounts (IRSA)**. This links the Kubernetes `valid-operator-sa` directly to an AWS IAM Role with a cryptographic OIDC trust handshake:
```bash
eksctl create iamserviceaccount \
    --cluster=payment-gitops-cluster \
    --namespace=default \
    --name=valid-operator-sa \
    --attach-policy-arn=arn:aws:iam::aws:policy/SecretsManagerReadWrite \
    --approve \
    --region us-east-1
