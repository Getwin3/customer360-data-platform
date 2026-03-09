CREATE TABLE lakehouse.silver.transactions (

    transaction_id STRING,
    customer_id STRING,
    amount DOUBLE,
    transaction_date TIMESTAMP

)
USING iceberg
PARTITIONED BY (days(transaction_date));