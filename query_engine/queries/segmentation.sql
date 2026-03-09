SELECT

    customer_id,

    CASE
        WHEN total_spent > 10000 THEN 'VIP'
        WHEN total_spent > 5000 THEN 'High Value'
        WHEN transaction_count > 10 THEN 'Loyal'
        ELSE 'Standard'
    END AS customer_segment

FROM lakehouse.gold.customer360