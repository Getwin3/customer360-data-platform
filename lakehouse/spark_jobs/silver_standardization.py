from pyspark.sql import SparkSession
from pyspark.sql.functions import lower, trim

spark = SparkSession.builder \
    .appName("SilverStandardization") \
    .getOrCreate()

bronze_df = spark.read.format("iceberg") \
    .load("lakehouse.bronze.customers")


clean_df = bronze_df \
    .withColumn("email", lower(trim(bronze_df.email))) \
    .withColumn("first_name", trim(bronze_df.first_name)) \
    .withColumn("last_name", trim(bronze_df.last_name))


clean_df.write \
    .format("iceberg") \
    .mode("overwrite") \
    .save("lakehouse.silver.customers")