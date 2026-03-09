CREATE TABLE lakehouse.gold.customer_dim (

    customer_id STRING,
    email STRING,
    phone STRING,
    first_name STRING,
    last_name STRING,

    effective_start_date TIMESTAMP,
    effective_end_date TIMESTAMP,

    is_current BOOLEAN

)
USING iceberg
PARTITIONED BY (is_current);