-- Create roles

CREATE ROLE data_engineer;
CREATE ROLE analyst;
CREATE ROLE compliance_officer;


-- Data engineer permissions

GRANT SELECT, INSERT, UPDATE
ON customer_profiles
TO data_engineer;


-- Analyst access (no PII)

GRANT SELECT(customer_id, segment, total_spent, transaction_count)
ON customer_profiles
TO analyst;


-- Compliance officer full access

GRANT SELECT
ON customer_profiles
TO compliance_officer;


-- Restrict direct access to PII fields

REVOKE SELECT(email, phone)
ON customer_profiles
FROM analyst;