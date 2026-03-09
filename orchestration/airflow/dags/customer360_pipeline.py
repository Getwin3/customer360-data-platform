from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "data-engineering",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5)
}

with DAG(
    dag_id="customer360_pipeline",
    default_args=default_args,
    description="End-to-end Customer360 data pipeline",
    schedule_interval="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False
) as dag:

    ingestion_api = BashOperator(
        task_id="api_ingestion",
        bash_command="python ingestion/python_ingestion/api_ingestion.py"
    )

    ingestion_file = BashOperator(
        task_id="file_ingestion",
        bash_command="python ingestion/python_ingestion/file_ingestion.py"
    )

    bronze_layer = BashOperator(
        task_id="bronze_ingestion",
        bash_command="spark-submit lakehouse/spark_jobs/bronze_ingestion.py"
    )

    silver_layer = BashOperator(
        task_id="silver_standardization",
        bash_command="spark-submit lakehouse/spark_jobs/silver_standardization.py"
    )

    entity_resolution = BashOperator(
        task_id="entity_resolution",
        bash_command="spark-submit lakehouse/spark_jobs/entity_resolution.py"
    )

    scd_type2 = BashOperator(
        task_id="scd_type2_customer",
        bash_command="spark-submit lakehouse/spark_jobs/scd_type2_customer.py"
    )

    gold_customer360 = BashOperator(
        task_id="gold_customer360",
        bash_command="spark-submit lakehouse/spark_jobs/gold_customer360.py"
    )

    segmentation = BashOperator(
        task_id="customer_segmentation",
        bash_command="spark-submit cdp_processing/spark/segmentation_engine.py"
    )

    feature_engineering = BashOperator(
        task_id="feature_generation",
        bash_command="spark-submit ml/feature_store/features.py"
    )

    churn_features = BashOperator(
        task_id="churn_feature_generation",
        bash_command="spark-submit cdp_processing/spark/churn_features.py"
    )

    train_model = BashOperator(
        task_id="train_churn_model",
        bash_command="python ml/models/churn_prediction.py"
    )

    ingestion_api >> ingestion_file >> bronze_layer
    bronze_layer >> silver_layer >> entity_resolution
    entity_resolution >> scd_type2 >> gold_customer360
    gold_customer360 >> segmentation >> feature_engineering
    feature_engineering >> churn_features >> train_model