# MinIO Bucket Structure

The Customer360 platform uses a layered data lake design.

bronze/
    raw ingestion data
    api/
    kafka/
    files/

silver/
    standardized data
    cleaned records
    deduplicated datasets

gold/
    analytics-ready datasets
    customer360 tables

feature-store/
    ML features

cdp/
    customer segmentation outputs