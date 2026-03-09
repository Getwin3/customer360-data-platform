import hashlib


def hash_value(value, salt="customer360"):

    """
    Irreversible hashing for PII anonymization.
    """

    combined = value + salt

    hashed = hashlib.sha256(combined.encode()).hexdigest()

    return hashed