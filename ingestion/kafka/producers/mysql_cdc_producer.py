import json
import logging
from kafka import KafkaProducer
import mysql.connector
from datetime import datetime
from governance.pii_detection.pii_scanner import detect_pii
from utils.pii_masking import mask_email

logging.basicConfig(level=logging.INFO)

KAFKA_TOPIC = "mysql_customers"
KAFKA_SERVER = "localhost:9092"


def create_producer():
    return KafkaProducer(
        bootstrap_servers=KAFKA_SERVER,
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )


def connect_mysql():

    return mysql.connector.connect(
        host="localhost",
        user="admin",
        password="admin",
        database="crm"
    )


def process_record(record):

    pii_fields = detect_pii(record)

    if "email" in pii_fields:
        record["email"] = mask_email(record["email"])

    record["cdc_timestamp"] = str(datetime.utcnow())

    return record


def stream_data():

    producer = create_producer()
    conn = connect_mysql()

    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM customers")

    for row in cursor:

        record = process_record(row)

        producer.send(KAFKA_TOPIC, record)

        logging.info(f"Published record {record['customer_id']}")

    producer.flush()


if __name__ == "__main__":
    stream_data()