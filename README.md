Databricks S3 CDC ETL Project

Features:
- Auto Loader ingestion from S3
- Delta Lake Bronze/Silver architecture
- Change Data Feed (CDF)
- Merge (UPSERT) logic
- Partitioning for performance
- Multi-thread ingestion orchestration

Run locally:
python jobs/pipeline_job.py

Deploy:
databricks bundle deploy
databricks bundle run etl_pipeline_job