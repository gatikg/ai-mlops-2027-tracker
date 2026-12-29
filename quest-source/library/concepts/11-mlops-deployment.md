# 11. MLOps, LLMOps and deployment

**MLOps** makes models repeatable, releasable and observable. A model can fail silently: no error, just worse decisions.

## Maturity, honestly

0. Notebook on a laptop
1. Script with tracked experiments and a registered model
2. Automated pipeline that trains, tests and deploys
3. Monitoring that triggers investigation or retraining

Most teams should aim for level 2 with good monitoring.

## Building blocks

- **Experiment tracking (MLflow, Weights & Biases):** record code version, data version, settings, metrics, files.
- **Model registry:** versions with stages or aliases, so you can roll back.
- **Data versioning (DVC, lakehouse tables):** reproduce the exact training set.
- **Feature store:** the same feature logic for training and serving, to avoid **training-serving skew**. Needs **point-in-time correct** joins. Skip it for small teams.
- **Pipelines (Airflow, Dagster, Prefect, Kubeflow):** ordered, retryable steps.
- **Tests:** data checks, unit tests, model quality gates against the current model, and checks on important slices.

## Serving styles

| Style | For |
|---|---|
| **Batch** | Daily scores. Simplest, so choose it when you can |
| **Online API** | Immediate decisions |
| **Streaming** | Reacting to events, such as fraud |
| **Edge** | Offline, private, on device |

## Releasing safely

- **Shadow:** new model runs silently beside the old one
- **Canary:** small share of traffic first *(applies to prompts too)*
- **Blue-green:** two environments, switch over, switch back
- **Rollback** must be one step and practised

## Monitoring

1. **Service:** delay, errors, load
2. **Data:** missing values, new categories, ranges, volume
3. **Drift:** compare recent with training data
4. **Quality:** real outcomes when they arrive, which may take weeks
5. **Business:** the number you were hired to move

- **Data drift:** inputs changed. **Concept drift:** the relationship changed. Drift doesn't always hurt, so it's a prompt to investigate, not an automatic retrain.
- **PSI rule of thumb:** below 0.1 small, 0.1 to 0.25 watch, above 0.25 look closely. It's a habit, not a law.
- **Feedback loops:** your model changes the data it later learns from. Keep a small random sample.

## LLMOps differences

- Prompts, retrieval settings and tool definitions are **versioned artefacts**
- Evals replace a single accuracy figure
- Cost per request is a first-class metric
- The provider can change or retire a model, so pin versions and keep a fallback
- **Gateway:** one place for routing, keys, budgets, caching and logs

## Infrastructure in brief

- **Docker** first. **Kubernetes** only when you have many services: *pod* (running unit), *deployment* (keeps copies), *service* (stable address), *HPA* (autoscaling).
- **Terraform:** infrastructure described in files, reviewed like code
- **Serverless:** pay per use, watch for cold starts
- **Secrets manager**, never environment files in Git
- **Cost:** spot machines for interruptible training, shut down idle GPUs, set budget alerts

**Run** `projects/starter-code/04_drift_monitor.py`.
