import logging
from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count, max, datediff, current_date

logging.basicConfig(level=logging.INFO)

spark = SparkSession.builder \
    .appName("CustomerFeatureStore") \
    .getOrCreate()


def load_transactions():
    logging.info("Loading transaction data from gold layer")
    return spark.read.parquet("s3a://gold/transactions")


def generate_features(transactions_df):

    logging.info("Generating behavioral features")

    features = transactions_df.groupBy("customer_id").agg(
        sum("amount").alias("total_spent"),
        count("*").alias("transaction_count"),
        max("transaction_date").alias("last_transaction_date")
    )

    features = features.withColumn(
        "days_since_last_transaction",
        datediff(current_date(), features.last_transaction_date)
    )

    return features


def save_features(features_df):

    logging.info("Saving features to feature store")

    features_df.write \
        .mode("overwrite") \
        .parquet("s3a://feature-store/customer_features")


def run_feature_pipeline():

    transactions = load_transactions()

    features = generate_features(transactions)

    save_features(features)

    logging.info("Feature generation pipeline completed")


if __name__ == "__main__":
    run_feature_pipeline()