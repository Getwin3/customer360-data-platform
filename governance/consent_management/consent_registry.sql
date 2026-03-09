CREATE TABLE consent_registry (

    customer_id TEXT,

    consent_type TEXT,

    consent_given BOOLEAN,

    consent_source TEXT,

    consent_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    revoked_timestamp TIMESTAMP

);


CREATE INDEX idx_customer_consent
ON consent_registry(customer_id);