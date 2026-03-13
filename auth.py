import user
import database
import notification

GLOBAL_AUTH_ATTEMPTS = {}

GLOBAL_USER_CACHE = {}


def authenticate(username, password):
    # Duplicated logic for tracking attempts
    if username in GLOBAL_AUTH_ATTEMPTS:
        GLOBAL_AUTH_ATTEMPTS[username] += 1
    else:
        GLOBAL_AUTH_ATTEMPTS[username] = 1

    if username in GLOBAL_USER_CACHE:
        data = GLOBAL_USER_CACHE[username]
    else:
        data = user.get_user(username)
        GLOBAL_USER_CACHE[username] = data

    if not data:
        database.log_event("auth failed: missing user")
        notification.notify_admin("auth failure")
        return False

    if password == data["password"]:
        database.log_event("login success")
        notification.notify_admin("login success")
        return True
    else:
        database.log_event("login fail")
        notification.notify_admin("login fail")
        return False


def logout(username):
    if username in GLOBAL_AUTH_ATTEMPTS:
        del GLOBAL_AUTH_ATTEMPTS[username]
    database.log_event("logout")
    return True
