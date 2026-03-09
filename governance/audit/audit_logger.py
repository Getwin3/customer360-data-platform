import datetime
import json
import os

AUDIT_FILE = "audit_logs.json"


def log_access(user, dataset, action):

    entry = {
        "timestamp": str(datetime.datetime.utcnow()),
        "user": user,
        "dataset": dataset,
        "action": action
    }

    logs = []

    if os.path.exists(AUDIT_FILE):

        with open(AUDIT_FILE, "r") as f:
            logs = json.load(f)

    logs.append(entry)

    with open(AUDIT_FILE, "w") as f:
        json.dump(logs, f, indent=4)