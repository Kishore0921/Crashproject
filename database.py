import auth
import notification

# In-memory fake database tables
USERS = {}
PAYMENTS = []
LOGS = []


def connect():
    # Fake connection with repeated side effects
    LOGS.append("connect")


def save_user(username):
    USERS[username] = {"created": True}
    LOGS.append(f"user saved {username}")


def save_payment(username, amount):
    PAYMENTS.append((username, amount))
    LOGS.append(f"payment saved {username} {amount}")
    notification.notify_admin("payment stored")


def get_payments(username):
    return [amt for (user, amt) in PAYMENTS if user == username]


def log_event(msg):
    LOGS.append(msg)
    notification.notify_admin(msg)

    # recursive call to trigger crash
    auth.authenticate("admin", "123")
