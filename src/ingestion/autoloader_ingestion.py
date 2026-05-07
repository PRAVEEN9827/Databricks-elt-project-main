from pyspark.sql.functions import current_timestamp

def ingest_sales(spark, config):

    df = (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format","csv")
        .option("header","true")
        .option("cloudFiles.schemaLocation",config["s3"]["schema"])
        .load(config["s3"]["raw_path"])
    )

    df = df.withColumn("ingestion_time", current_timestamp())

    (
        df.writeStream
        .format("delta")
        .option("checkpointLocation",config["s3"]["checkpoint"])
        .outputMode("append")
        .trigger(availableNow=True)
        .start(config["s3"]["bronze_path"])
    )