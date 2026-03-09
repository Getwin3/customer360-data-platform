import uuid
import json
import os

TOKEN_STORE_FILE = "token_store.json"


def load_store():
    if os.path.exists(TOKEN_STORE_FILE):
        with open(TOKEN_STORE_FILE, "r") as f:
            return json.load(f)
    return {}


def save_store(store):
    with open(TOKEN_STORE_FILE, "w") as f:
        json.dump(store, f)


def tokenize(value):
    """
    Replace sensitive values with tokens.
    Used for emails, phone numbers, etc.
    """

    store = load_store()

    token = str(uuid.uuid4())
    store[token] = value

    save_store(store)

    return token


def detokenize(token):
    """
    Reverse lookup for authorized systems.
    """

    store = load_store()

    return store.get(token, None)