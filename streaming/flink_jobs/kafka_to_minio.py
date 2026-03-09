import json
import logging
from pyflink.datastream import StreamExecutionEnvironment
from pyflink.datastream.connectors.kafka import KafkaSource
from pyflink.common.serialization import SimpleStringSchema
from pyflink.common import WatermarkStrategy
from storage.minio.minio_client import upload_json

logging.basicConfig(level=logging.INFO)

KAFKA_TOPIC = "mysql_customers"


def process_event(event):

    try:

        record = json.loads(event)

        upload_json(
            bucket="bronze",
            object_name=f"kafka/{record['customer_id']}.json",
            data=record
        )

        logging.info(f"Stored event for {record['customer_id']}")

    except Exception as e:

        logging.error(f"Failed processing event: {str(e)}")


def main():

    env = StreamExecutionEnvironment.get_execution_environment()

    kafka_source = KafkaSource.builder() \
        .set_bootstrap_servers("localhost:9092") \
        .set_topics(KAFKA_TOPIC) \
        .set_group_id("customer-stream") \
        .set_value_only_deserializer(SimpleStringSchema()) \
        .build()

    stream = env.from_source(
        kafka_source,
        WatermarkStrategy.no_watermarks(),
        "Kafka Source"
    )

    stream.map(lambda x: process_event(x))

    env.execute("Kafka to MinIO Streaming Pipeline")


if __name__ == "__main__":
    main()