# Partition Strategy

Partitioning improves query performance and reduces scan cost.

## Transaction Table

Partition by:

transaction_date

Example:

PARTITIONED BY (days(transaction_date))

Benefits

• faster time-series queries  
• partition pruning  
• lower compute cost


## Customer Dimension

Partition by:

is_current

Example:

PARTITIONED BY (is_current)

Benefits

• quick access to active customers


## Feature Store

Partition by:

generation_date

Example:

PARTITIONED BY (generation_date)