Customer360 Lakehouse Architecture

1 Data Ingestion
Kafka producers capture data from APIs, databases, and flat files.

2 Streaming Layer
Apache Flink processes streaming events and writes to MinIO staging.

3 Lakehouse
Spark transforms raw data into Bronze, Silver, and Gold layers using Iceberg tables.

4 Query Layer
Trino provides federated SQL access.

5 CDP Processing
Customer segmentation and feature engineering using Spark.

6 Governance
PII detection, anonymization, consent management, and access controls.

7 ML
Feature store feeds churn prediction models.