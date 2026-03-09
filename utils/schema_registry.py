import json
import logging

logging.basicConfig(level=logging.INFO)

SCHEMA_FILE = "ingestion/kafka/schemas/customer.avsc"


def load_schema():

    """
    Load the Avro schema used for customer records.
    """

    with open(SCHEMA_FILE) as f:
        schema = json.load(f)

    return schema


def validate_record(record):

    """
    Validate incoming record against schema fields.
    """

    schema = load_schema()

    required_fields = [field["name"] for field in schema["fields"]]

    missing_fields = []

    for field in required_fields:
        if field not in record:
            missing_fields.append(field)

    if missing_fields:
        raise Exception(
            f"Schema validation failed. Missing fields: {missing_fields}"
        )

    return True


def print_schema():

    schema = load_schema()

    logging.info("Loaded schema:")
    logging.info(schema)