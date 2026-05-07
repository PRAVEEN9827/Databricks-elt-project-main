from pyspark.sql.functions import col

def transform_sales(df):

    transformed = (
        df
        .filter(col("amount").isNotNull())
        .withColumnRenamed("cust_id","customer_id")
    )

    return transformed