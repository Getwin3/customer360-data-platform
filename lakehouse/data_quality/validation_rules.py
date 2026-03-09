def validate_customer(df):

    if df.filter("customer_id IS NULL").count() > 0:
        raise Exception("Customer ID cannot be null")

    if df.filter("email IS NULL").count() > 0:
        raise Exception("Email missing")

    return True