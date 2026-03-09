import json
import logging
from pyflink.datastream import StreamExecutionEnvironment
from pyflink.datastream.connectors.kafka import KafkaSource
from pyflink.common.serialization import SimpleStringSchema
from pyflink.common import WatermarkStrategy

logging.basicConfig(level=logging.INFO)

KAFKA_TOPIC = "mysql_customers"


seen_customers = set()


def deduplicate(event):

    record = json.loads(event)

    customer_id = record.get("customer_id")

    if customer_id in seen_customers:

        logging.info(f"Duplicate event ignored: {customer_id}")

        return None

    seen_customers.add(customer_id)

    return record


def process_stream():

    env = StreamExecutionEnvironment.get_execution_environment()

    kafka_source = KafkaSource.builder() \
        .set_bootstrap_servers("localhost:9092") \
        .set_topics(KAFKA_TOPIC) \
        .set_group_id("deduplication-job") \
        .set_value_only_deserializer(SimpleStringSchema()) \
        .build()

    stream = env.from_source(
        kafka_source,
        WatermarkStrategy.no_watermarks(),
        "Kafka Source"
    )

    cleaned_stream = stream.map(lambda x: deduplicate(x)) \
        .filter(lambda x: x is not None)

    cleaned_stream.print()

    env.execute("Customer Event Deduplication Stream")


if __name__ == "__main__":
    process_stream()