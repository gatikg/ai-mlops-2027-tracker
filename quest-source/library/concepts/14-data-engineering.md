# 14. Data engineering

- **OLTP and OLAP:** OLTP handles many small transactions (Postgres). OLAP scans lots of data for analysis (Snowflake, BigQuery, Databricks). Columnar storage makes the second fast.
- **ETL and ELT:** transform before loading, or load raw data and transform inside the warehouse. ELT is common now.
- **Warehouse, lake, lakehouse:** structured tables; raw files; files with table features such as transactions (**Delta Lake, Apache Iceberg**).
- **Medallion layers:** bronze (raw) → silver (cleaned) → gold (ready for business).
- **Parquet:** compressed, columnar file format. Default for analytics.

## Modelling

- **Star schema:** facts (events) and dimensions (descriptions). State the **grain** first: "one row per order line".
- **Slowly changing dimensions:** type 1 overwrites, type 2 keeps history with valid-from and valid-to dates.
- **dbt:** SQL transformations with version control, tests and documentation.

## Pipelines

- **Airflow:** schedules steps as a **DAG**. Tasks should be **idempotent**, so running twice gives the same result.
- **Incremental loads:** use a watermark or change data capture (**CDC**) instead of reloading everything.
- **Backfill:** re-run history safely by partition.
- **Late data:** reprocess a recent window.
- **Quality checks:** uniqueness, nulls, allowed values, freshness, row counts. Stop bad data before it spreads.
- **Data contracts:** an agreed schema between producer and user.
- **Lineage:** what feeds what.

## Spark

- **Lazy:** transformations build a plan, and actions run it.
- **Shuffle:** moving data between machines, for joins and group-bys. The usual cause of slowness.
- **Skew:** one key has far more rows. Fix with broadcast joins, salting or adaptive execution.
- **Broadcast join:** copy the small table everywhere and avoid a shuffle.
- `repartition` shuffles. `coalesce` reduces partitions without a full shuffle.
- Prefer built-in functions to Python UDFs.

## Streaming

- **Kafka:** a durable log. **Topics** split into **partitions**, with order kept only inside a partition. **Consumer groups** share the work.
- **Delivery:** at most once, at least once, exactly once. In practice use at-least-once plus idempotent writes.
- **Windows and watermarks:** group by event time, and decide how long to wait for stragglers.
- Ask first whether you need streaming at all. Hourly batches are often enough.

## Data for AI

Document pipelines are data pipelines: parsing, deduplication, permissions, freshness, deletion. A data engineer who can also build a good RAG ingestion pipeline is in a strong position.

**Popular practice projects:** stock market streaming with Kafka, Azure Databricks with Power BI end to end, a Twitter pipeline with Airflow, Uber analytics on Google Cloud, COVID analysis on Azure. See Project 2 for a fresher version, since free Twitter data access has largely gone.
