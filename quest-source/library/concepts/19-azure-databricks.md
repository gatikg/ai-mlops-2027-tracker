# 19. Azure and Databricks, the main path

Your plan uses Azure first. AWS and Google equivalents are in the [cloud map](15-cloud-kubernetes-devops.md). Ideas transfer, so an AWS post isn't out of reach.

## Azure in the order you need it

1. **Subscription → resource group → resource.** Group what you'll delete together. Set a **budget alert on day one**
2. **Entra ID** is who you are. **RBAC** is what you may do, at which level
3. **Managed identity:** Azure gives your app an identity, so there's no password to store. Use it everywhere you can
4. **Key Vault** for the secrets that remain
5. **Container Registry** holds images. **Container Apps** runs them, and can scale to zero
6. **Virtual network and private endpoints** keep traffic off the public internet. Many companies require it
7. **Azure Monitor, Log Analytics and Application Insights** for logs, metrics and traces
8. **Event Hubs** for streams (Kafka-compatible), **Service Bus** for work queues
9. **Bicep** is Azure's own infrastructure language, and AI-300 names it. **Terraform** works across clouds. Learn Terraform properly and be able to read Bicep

## Azure Machine Learning

| Part | What it's for |
|---|---|
| Workspace, registry | Home for one team's work, and sharing across workspaces |
| Data assets, environments, components | Versioned inputs, dependencies and pipeline steps |
| Jobs, sweep jobs, pipelines | Training, tuning, and joining steps |
| MLflow | Tracking and the model registry |
| Online endpoint | Real-time predictions, with traffic split for canary and rollback |
| Batch endpoint | Scoring large files |
| Model monitoring | Drift and quality, with alerts |

## Microsoft Foundry

Where generative apps are built on Azure: a model catalogue, agents, evaluation, tracing, content safety and knowledge search. It was called Azure AI Studio, then Azure AI Foundry, so old tutorials use other names.
- **Deployment types:** pay per token, or **provisioned throughput units (PTUs)**, which reserve capacity for steady heavy use
- **Azure AI Search** gives keyword, vector and hybrid search with semantic ranking
- **Microsoft Agent Framework 1.0** (April 2026) [combines Semantic Kernel and AutoGen](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/). New work should start there, not on the older two

## Databricks

- **Unity Catalog:** `catalog.schema.table`, with permissions, lineage, tags, row filters and column masks in one place
- **Managed or external tables:** Databricks owns the files, or you do. Dropping a managed table removes its data too
- **Delta Lake:** transactions on files. `MERGE` for upserts, **time travel** to old versions, `OPTIMIZE` to compact, `VACUUM` to delete old files (which ends time travel to them)
- **Liquid clustering:** the current default for laying out data, ahead of partitions and Z-ordering
- **Auto Loader:** picks up new files as they arrive, and copes with schema changes
- **Lakeflow:** Connect (ingestion), Spark Declarative Pipelines (tables with quality **expectations**), Jobs (scheduling). Older posts say Delta Live Tables and Workflows
- **Declarative Automation Bundles:** your jobs and pipelines as code, deployed from CI. Formerly Asset Bundles
- **Compute:** job clusters for scheduled work, serverless for quick starts, SQL warehouses for BI. All-purpose clusters left running are the classic waste

## Fixing a slow Spark job

1. Open the **Spark UI** and find the longest stage
2. One task far slower than the rest? **Skew.** Use adaptive execution, a broadcast join or salting
3. Lots of shuffle? Filter earlier, select fewer columns, broadcast the small side
4. Spilling to disk? More memory per task, or smaller partitions
5. Thousands of tiny files? `OPTIMIZE`
6. Record the time and cost before and after

## Snowflake and BigQuery, in case the post says so

Both separate storage from compute. Snowflake bills for virtual warehouses by time running. BigQuery can bill by data scanned, so partition, cluster and never `SELECT *`. SQL, modelling and quality tests carry over.

**Exams on this page:** Databricks Data Engineer Associate and AI-103 are in your plan. AI-300 and DP-750 are optional. **Build:** projects 1 and 2.
