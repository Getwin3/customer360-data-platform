import requests
import json
import logging
from storage.minio.minio_client import upload_json

logging.basicConfig(level=logging.INFO)

API_URL = "https://api.example.com/customers"


def fetch():

    response = requests.get(API_URL)

    if response.status_code != 200:
        raise Exception("API error")

    return response.json()


def ingest():

    data = fetch()

    upload_json(
        bucket="bronze",
        object_name="api/customers.json",
        data=data
    )

    logging.info("Uploaded API data to MinIO bronze layer")


if __name__ == "__main__":
    ingest()