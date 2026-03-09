from minio import Minio
import json
import logging
import os

logging.basicConfig(level=logging.INFO)


client = Minio(
    "localhost:9000",
    access_key="admin",
    secret_key="password",
    secure=False
)


def upload_file(bucket, object_name, file_path):

    if not client.bucket_exists(bucket):
        client.make_bucket(bucket)

    client.fput_object(
        bucket,
        object_name,
        file_path
    )

    logging.info(f"Uploaded {object_name} to {bucket}")


def upload_json(bucket, object_name, data):

    temp_file = "temp_upload.json"

    with open(temp_file, "w") as f:
        json.dump(data, f)

    upload_file(bucket, object_name, temp_file)

    os.remove(temp_file)