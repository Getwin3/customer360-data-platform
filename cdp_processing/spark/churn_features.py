from pyspark.sql import SparkSession
from pyspark.sql.functions import max, datediff, current_date, count

spark = SparkSession.builder \
    .appName("ChurnFeatureEngineering") \
    .getOrCreate()

transactions = spark.read.parquet("s3a://gold/transactions")

customer_activity = transactions.groupBy("customer_id") \
    .agg(
        max("transaction_date").alias("last_transaction_date"),
        count("*").alias("transaction_count")
    )

features = customer_activity \
    .withColumn(
        "days_since_last_transaction",
        datediff(current_date(), customer_activity.last_transaction_date)
    )

features.write \
    .mode("overwrite") \
    .parquet("s3a://features/churn")