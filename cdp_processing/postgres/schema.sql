CREATE TABLE customer_profiles (

    customer_id TEXT PRIMARY KEY,

    email TEXT,
    phone TEXT,

    segment TEXT,

    total_spent NUMERIC,
    transaction_count INT,

    churn_score NUMERIC,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE customer_segments (

    customer_id TEXT,
    segment TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE churn_predictions (

    customer_id TEXT,
    churn_probability NUMERIC,
    prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);