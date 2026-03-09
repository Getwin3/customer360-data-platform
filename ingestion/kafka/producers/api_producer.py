import json
import logging
import requests
from kafka import KafkaProducer
from governance.pii_detection.pii_scanner import detect_pii

logging.basicConfig(level=logging.INFO)

API_URL = "https://api.example.com/customers"
TOPIC = "api_customers"


def create_producer():

    return KafkaProducer(
        bootstrap_servers="localhost:9092",
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )


def fetch_api_data():

    response = requests.get(API_URL)

    if response.status_code != 200:
        raise Exception("API request failed")

    return response.json()["customers"]


def publish():

    producer = create_producer()

    customers = fetch_api_data()

    for record in customers:

        pii = detect_pii(record)

        record["pii_detected"] = list(pii.keys())

        producer.send(TOPIC, record)

        logging.info(f"Sent API record {record.get('customer_id')}")

    producer.flush()


if __name__ == "__main__":
    publish()