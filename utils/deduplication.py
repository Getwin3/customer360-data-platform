import logging

logging.basicConfig(level=logging.INFO)


def deduplicate_records(records, key):

    """
    Remove duplicate records using a unique key.
    """

    seen = set()
    unique_records = []

    for record in records:

        record_key = record.get(key)

        if record_key not in seen:

            seen.add(record_key)
            unique_records.append(record)

        else:

            logging.info(f"Duplicate record removed: {record_key}")

    return unique_records


def deduplicate_dataframe(df, column):

    """
    Spark dataframe deduplication helper.
    """

    return df.dropDuplicates([column])