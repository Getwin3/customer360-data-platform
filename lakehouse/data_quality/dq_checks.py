from pyspark.sql import SparkSession
from lakehouse.data_quality.validation_rules import validate_customer

spark = SparkSession.builder \
    .appName("DQChecks") \
    .getOrCreate()

df = spark.read.format("iceberg") \
    .load("lakehouse.silver.customers")

validate_customer(df)

print("Data quality checks passed")