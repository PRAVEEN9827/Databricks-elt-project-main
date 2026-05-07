from pyspark.sql import SparkSession

def create_spark():
    spark = (
        SparkSession.builder
        .appName("s3-cdc-etl")
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )
    return spark