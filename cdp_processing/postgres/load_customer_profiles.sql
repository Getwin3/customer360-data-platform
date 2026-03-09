INSERT INTO customer_profiles (
    customer_id,
    email,
    phone,
    segment,
    total_spent,
    transaction_count
)

SELECT
    c.customer_id,
    c.email,
    c.phone,
    s.segment,
    t.total_spent,
    t.transaction_count

FROM
    customer_master c

JOIN customer_segments s
    ON c.customer_id = s.customer_id

JOIN customer_transactions t
    ON c.customer_id = t.customer_id;