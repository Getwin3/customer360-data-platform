from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp

spark = SparkSession.builder \
    .appName("BronzeIngestion") \
    .config("spark.sql.catalog.lakehouse", "org.apache.iceberg.spark.SparkCatalog") \
    .getOrCreate()


raw_df = spark.read.json("s3a://bronze/api/customers.json")

bronze_df = raw_df.withColumn(
    "ingestion_timestamp",
    current_timestamp()
)

bronze_df.write \
    .format("iceberg") \
    .mode("append") \
    .save("lakehouse.bronze.customers")