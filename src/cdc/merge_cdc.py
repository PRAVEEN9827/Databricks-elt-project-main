from delta.tables import DeltaTable

def merge_sales(spark, source_df, silver_path):

    delta_table = DeltaTable.forPath(spark, silver_path)

    (
        delta_table.alias("target")
        .merge(
            source_df.alias("source"),
            "target.order_id = source.order_id"
        )
        .whenMatchedUpdateAll()
        .whenNotMatchedInsertAll()
        .execute()
    )