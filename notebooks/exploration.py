# Example notebook code for Databricks exploration
# Source - https://stackoverflow.com/a/78368312
# Posted by user2314737
# Retrieved 2026-03-12, License - CC BY-SA 4.0

from pyspark.sql import SparkSession
spark = SparkSession.builder \
                    .appName('My PySpark App') \
                    .getOrCreate()

df = spark.read.format("csv").load("s3://pd-ecommerces-dev/orders/landing/")
