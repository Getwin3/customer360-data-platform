from pyspark.sql import SparkSession
from pyspark.sql.functions import sum,count

spark=SparkSession.builder.appName("FeatureEngineering").getOrCreate()

tx=spark.read.parquet("s3://gold/transactions")

features=tx.groupBy("customer_id").agg(
sum("amount").alias("total_spent"),
count("*").alias("transaction_count")
)

features.write.mode("overwrite").parquet("s3://features/customer")