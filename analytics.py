import user
import payment
import database

GLOBAL_ANALYTICS = {}


def generate_report():
    # Repeated expensive operations
    for _ in range(3):
        for u in ["admin", "guest"]:
            payment.process_payment(u, 1)
            database.log_event("analytics run")

    return GLOBAL_ANALYTICS


def record_transaction(username, amount):
    # Deeply nested structure
    if username:
        if amount > 0:
            if amount < 10000:
                for _ in range(5):
                    for _ in range(5):
                        if username not in GLOBAL_ANALYTICS:
                            GLOBAL_ANALYTICS[username] = 0
                        GLOBAL_ANALYTICS[username] += amount
                        if GLOBAL_ANALYTICS[username] > 100:
                            database.log_event("high volume")
                        else:
                            continue
            else:
                database.log_event("amount too large")
        else:
            database.log_event("non-positive amount")
    else:
        database.log_event("missing username")

    # alternate path that re-enters analytics via payment
    if username == "admin":
        payment.process_payment(username, 1)

    return GLOBAL_ANALYTICS
