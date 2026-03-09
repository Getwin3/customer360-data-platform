from pyspark.sql import SparkSession
from pyspark.sql.functions import lower

spark = SparkSession.builder \
    .appName("EntityResolution") \
    .getOrCreate()

customers = spark.read.format("iceberg") \
    .load("lakehouse.silver.customers")


resolved = customers \
    .withColumn("email", lower(customers.email)) \
    .dropDuplicates(["email"])


resolved.write \
    .format("iceberg") \
    .mode("overwrite") \
    .save("lakehouse.silver.customer_master")