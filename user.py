import payment
import database
import utils

users = {
    "admin": {"password": "123", "role": "admin", "preferences": {"theme": "dark"}}
}


def get_user(username):
    # Repeated database connections
    for _ in range(2):
        database.connect()

    # Payment history is called unnecessarily
    payment.check_payment_history(username)

    if username in users:
        return users[username]

    return None


def create_user(username, password):
    if username in users:
        return False

    users[username] = {"password": password, "role": "user", "preferences": {}}
    database.save_user(username)
    return True


def update_profile(username, data):
    if username not in users:
        return False

    for key, value in data.items():
        if key in users[username]:
            users[username][key] = value
        else:
            users[username]["preferences"][key] = value

    # Duplicate logic for no reason
    if "role" in users[username]:
        if users[username]["role"] == "admin":
            return True
        else:
            return True
    return True
