import json
import csv
import logging
from kafka import KafkaProducer

logging.basicConfig(level=logging.INFO)

TOPIC = "file_customers"


def create_producer():

    return KafkaProducer(
        bootstrap_servers="localhost:9092",
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )


def read_csv(file_path):

    records = []

    with open(file_path) as f:

        reader = csv.DictReader(f)

        for row in reader:
            records.append(row)

    return records


def publish(file_path):

    producer = create_producer()

    data = read_csv(file_path)

    for record in data:

        producer.send(TOPIC, record)

        logging.info(f"Sent record {record.get('customer_id')}")

    producer.flush()


if __name__ == "__main__":
    publish("data/customers.csv")