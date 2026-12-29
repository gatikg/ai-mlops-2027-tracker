# 15. Cloud, Kubernetes and DevOps

Ops roles, and more AI roles each year, expect you to run what you build. Learn **one** cloud well. Yours is Azure, with its own [page](19-azure-databricks.md). This page has the shared ideas and AWS, your second cloud.

## The cloud map

| Need | AWS | Azure | Google Cloud |
|---|---|---|---|
| Virtual machine | EC2 | Virtual Machines | Compute Engine |
| Files and objects | S3 | Blob Storage | Cloud Storage |
| Containers without servers | ECS Fargate | Container Apps | Cloud Run |
| Kubernetes | EKS | AKS | GKE |
| Functions | Lambda | Functions | Cloud Run functions |
| Postgres | RDS, Aurora | Azure Database | Cloud SQL, AlloyDB |
| Queue | SQS | Service Bus | Pub/Sub |
| ML platform | SageMaker AI | Azure Machine Learning | Google's ML and agent platform |
| Models through an API | Bedrock | Microsoft Foundry | Same platform |
| Permissions | IAM | Entra ID + RBAC | IAM |
| Secrets | Secrets Manager | Key Vault | Secret Manager |

Vendors rename things often, so check current names.

## AWS in the order you need it

1. **IAM:** who can do what. Use **roles** with temporary credentials, never long-lived keys in code. Deny wins over allow
2. **Networking:** a **VPC** is your private network. **Public subnets** reach the internet directly; **private** ones go out through a NAT gateway, which costs money even when idle. **Security groups** are firewalls around each resource
3. **Storage:** S3 with public access blocked, versioning and lifecycle rules
4. **Compute:** containers on Fargate first, EKS once you need Kubernetes
5. **Observability:** CloudWatch logs, metrics and alarms
6. **Cost:** set a budget alert **on day one**. Destroy what you aren't using. NAT gateways, load balancers, EKS clusters and GPUs are the usual surprises

## Linux and networking basics

`ps`, `top`, `df -h`, `journalctl`, `ss -tulpn`, `curl -v`, `dig`, file permissions, SSH keys.
**What happens when you open a URL?** DNS → TCP → TLS → HTTP request → load balancer → app → response. Know what fails at each step.

## Docker

- Order layers from least to most changed, so the cache works
- **Multi-stage builds:** compile in one image, ship a smaller one
- Run as a non-root user, pin versions, scan for vulnerabilities
- ML images get huge. Mount or download model weights instead of baking them in, unless start-up time demands it

## Kubernetes

- **Control plane:** API server, etcd (the state), scheduler, controllers. **Nodes** run the kubelet and your pods
- The core idea: you **declare** what you want, and controllers keep moving reality towards it
- **Deployment:** stateless apps. **StatefulSet:** stable names and storage. **DaemonSet:** one per node. **Job/CronJob:** run and finish
- **Service:** stable address inside. **Ingress** or the newer **Gateway API:** traffic from outside
- **ConfigMap, Secret:** settings. Secrets are only encoded by default, so turn on encryption or use a secrets manager
- **Requests and limits:** requests decide placement. Going over a memory limit kills the container (OOMKilled); going over a CPU limit slows it down
- **Probes:** *readiness* controls traffic, *liveness* restarts, *startup* protects slow starters such as model servers
- **RBAC and NetworkPolicy:** least privilege for people and pods
- **Helm** packages manifests. **Kustomize** patches them

**Debugging order:** `kubectl get pods` → `describe` (read the events) → `logs --previous` → `exec` → check service selectors and endpoints.

| Symptom | Usually |
|---|---|
| ImagePullBackOff | Wrong tag, or no registry access |
| CrashLoopBackOff | App exits. Look at previous logs |
| Pending | Not enough CPU, memory or GPU, or an unmatched taint |
| Running but no traffic | Readiness failing, or a label mismatch |

## Terraform

- **State** records what exists. Store it remotely, encrypted and locked, since it can contain secrets
- `plan` in the pull request, `apply` after review
- **Modules** for reuse. **Drift** is when reality no longer matches the code
- Never edit by hand what Terraform manages

## CI/CD and GitOps

Commit → lint and test → build image → scan → push → deploy to staging → smoke test and evals → canary → full.
**GitOps (Argo CD, Flux):** Git holds the desired state, and the cluster pulls it. Rolling back means reverting a commit.
Let GitHub Actions reach the cloud with **OIDC**, so no long-lived keys are stored.

## Reliability

- **SLI:** what you measure. **SLO:** your target. **Error budget:** how much failure is allowed. 99.9% a month is about 43 minutes
- **Four signals:** latency, traffic, errors, saturation. Prometheus collects, Grafana shows
- **Blameless incident review:** timeline, impact, causes, actions with owners

## AI on Kubernetes

- GPUs appear through device plugins, and newer clusters use **Dynamic Resource Allocation** for finer sharing
- Scale model servers on **queue length or tokens waiting**, not CPU
- Ordinary round-robin wastes prefix caches. The **Gateway API Inference Extension** sends each request to a good server
- [**llm-d**](https://www.cncf.io/blog/2026/03/24/welcome-llm-d-to-the-cncf-evolving-kubernetes-into-sota-ai-infrastructure/) joined CNCF's Sandbox in March 2026. It adds cache-aware routing, separate prefill and decode, and tiered KV cache on top of engines like vLLM. **KServe** manages model deployments above it
- Loading weights is slow, so plan for cold starts with a warm minimum

**Practise free:** `kind` or `minikube` on your laptop covers nearly everything above except GPUs and cloud networking.

**Build:** Project 1, then tough project 13.
