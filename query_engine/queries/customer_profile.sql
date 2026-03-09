SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,

    COUNT(t.transaction_id) AS total_transactions,
    SUM(t.amount) AS total_spent,
    MAX(t.transaction_date) AS last_transaction

FROM lakehouse.gold.customer360 c

LEFT JOIN lakehouse.silver.transactions t
ON c.customer_id = t.customer_id

GROUP BY
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email