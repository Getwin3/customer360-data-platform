from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count, when

spark = SparkSession.builder \
    .appName("CustomerSegmentationEngine") \
    .getOrCreate()

transactions = spark.read.parquet("s3a://gold/transactions")

customer_metrics = transactions.groupBy("customer_id") \
    .agg(
        sum("amount").alias("total_spent"),
        count("*").alias("transaction_count")
    )

segmented = customer_metrics \
    .withColumn(
        "segment",
        when(customer_metrics.total_spent > 10000, "VIP")
        .when(customer_metrics.total_spent > 5000, "High Value")
        .when(customer_metrics.transaction_count > 10, "Loyal")
        .otherwise("Standard")
    )

segmented.write \
    .mode("overwrite") \
    .parquet("s3a://cdp/segments")