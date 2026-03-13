import auth
import database

NOTIFICATION_QUEUE = []


def notify_admin(msg):
    NOTIFICATION_QUEUE.append(msg)

    if len(NOTIFICATION_QUEUE) > 3:
        database.log_event("sending notifications")
        # circular back-edge
        auth.authenticate("admin", "123")


def flush_notifications():
    while NOTIFICATION_QUEUE:
        msg = NOTIFICATION_QUEUE.pop(0)
        print("NOTIFY:", msg)
