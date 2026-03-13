from flask import Flask, render_template, redirect, url_for
import auth
import user
import payment
import analytics
import notification

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    auth.authenticate("admin", "123")
    return redirect(url_for("home"))

@app.route("/profile")
def profile():
    profile = user.get_user("admin")
    return f"<pre>{profile}</pre>"

@app.route("/pay")
def pay():
    payment.process_payment("admin", 500)
    return redirect(url_for("home"))

@app.route("/analytics")
def analytics_view():
    analytics.generate_report()
    return "Analytics triggered"

if __name__ == "__main__":
    app.run(debug=True)
