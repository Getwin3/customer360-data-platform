def mask_email(email):

 name,domain=email.split("@")

 return name[0]+"***@"+domainimport hashlib


def mask_email(email):

    """
    Mask email for analytics usage.
    """

    name, domain = email.split("@")

    return name[0] + "***@" + domain


def mask_phone(phone):

    """
    Mask phone numbers while preserving format.
    """

    if len(phone) < 6:
        return "******"

    return phone[:2] + "******" + phone[-2:]


def hash_value(value, salt="customer360"):

    """
    Hash sensitive values using SHA256.
    """

    combined = value + salt

    hashed = hashlib.sha256(combined.encode()).hexdigest()

    return hashed


def anonymize_customer_record(record):

    """
    Apply PII masking on sensitive fields.
    """

    if "email" in record:
        record["email"] = mask_email(record["email"])

    if "phone" in record:
        record["phone"] = mask_phone(record["phone"])

    return record