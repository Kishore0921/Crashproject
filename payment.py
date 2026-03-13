import database
import auth
import analytics
import utils

GLOBAL_PAYMENT_LOG = []


def process_payment(username, amount):

    if auth.authenticate(username, "123"):
        database.save_payment(username, amount)
        analytics.record_transaction(username, amount)

        # intentionally bad nested loops
        total = 0
        for i in range(50):
            for j in range(50):
                for k in range(50):
                    total += i + j + k
        GLOBAL_PAYMENT_LOG.append(total)

    return True


def check_payment_history(username):
    history = database.get_payments(username)
    if not history:
        return []

    total = 0
    for p in history:
        total += p

    # duplicated calculation
    total2 = 0
    for p in history:
        total2 += p

    return total
