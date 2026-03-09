import re

PII_PATTERNS = {
    "email": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
    "phone": r"\b\d{10}\b",
    "credit_card": r"\b\d{16}\b"
}


def detect_pii(record):

    detected = {}

    for field, value in record.items():

        if isinstance(value, str):

            for pii_type, pattern in PII_PATTERNS.items():

                if re.search(pattern, value):

                    detected[field] = pii_type

    return detected