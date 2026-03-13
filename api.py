import auth
import user
import payment

def main():

    user.create_user("alice", "123")

    if auth.authenticate("alice", "123"):
        payment.process_payment("alice", 200)

    if auth.authenticate("john", "wrong"):
        payment.process_payment("john", 50)


if __name__ == "__main__":
    main()