from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count

spark = SparkSession.builder \
    .appName("Customer360Gold") \
    .getOrCreate()

customers = spark.read.format("iceberg") \
    .load("lakehouse.gold.customer_dim")

transactions = spark.read.format("iceberg") \
    .load("lakehouse.silver.transactions")


metrics = transactions.groupBy("customer_id") \
    .agg(
        sum("amount").alias("total_spent"),
        count("*").alias("transaction_count")
    )


customer360 = customers.join(
    metrics,
    "customer_id",
    "left"
)


customer360.write \
    .format("iceberg") \
    .mode("overwrite") \
    .save("lakehouse.gold.customer360")