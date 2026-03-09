import json
import logging
from storage.minio.minio_client import upload_file

logging.basicConfig(level=logging.INFO)


def ingest(file_path):

    upload_file(
        bucket="bronze",
        object_name="files/customers.json",
        file_path=file_path
    )

    logging.info("File uploaded to MinIO")


if __name__ == "__main__":

    ingest("data/customers.json")