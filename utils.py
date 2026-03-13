import auth
import database

GLOBAL_UTILS_CACHE = {}


def notify_admin(msg):
    print("ADMIN LOG:", msg)

    if msg not in GLOBAL_UTILS_CACHE:
        GLOBAL_UTILS_CACHE[msg] = 1
    else:
        GLOBAL_UTILS_CACHE[msg] += 1

    # Bad coupling: call into auth and database
    if msg == "login success":
        auth.authenticate("admin", "123")
    if msg == "payment stored":
        database.log_event("payment log")
