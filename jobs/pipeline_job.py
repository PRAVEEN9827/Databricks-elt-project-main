import sys
import os

PROJECT_ROOT = "/Workspace/Users/pkd22059@gmail.com/.bundle/s3-cdc-etl-project/dev/files"
sys.path.insert(0, os.path.abspath(PROJECT_ROOT))

import yaml
from concurrent.futures import ThreadPoolExecutor
from src.utils.spark_session import create_spark
from src.ingestion.autoloader_ingestion import ingest_sales

def run_pipeline():

    spark = create_spark()

    with open(os.path.join(PROJECT_ROOT, "configs/app_config.yaml")) as f:
        config = yaml.safe_load(f)

    tables = ["sales"]

    def run(table):
        ingest_sales(spark, config)

    with ThreadPoolExecutor(max_workers=3) as executor:
        executor.map(run, tables)

if __name__ == "__main__":
    run_pipeline()