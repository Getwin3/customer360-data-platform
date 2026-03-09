from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp, lit

spark = SparkSession.builder \
    .appName("SCDType2Customer") \
    .getOrCreate()

updates = spark.read.format("iceberg") \
    .load("lakehouse.silver.customer_master")


updates = updates \
    .withColumn("effective_start_date", current_timestamp()) \
    .withColumn("effective_end_date", lit(None)) \
    .withColumn("is_current", lit(True))


updates.write \
    .format("iceberg") \
    .mode("append") \
    .save("lakehouse.gold.customer_dim")