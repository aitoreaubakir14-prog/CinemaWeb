import json, os
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
from booking import select_seat
from price import ticket_price

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Модель: сеанс, зал, орындар (True = бос емес)
SHOW = {"film": "Аватар", "time": "19:00", "hall": 1}
seats = {n: n in (4, 5, 12) for n in range(1, 33)}


def load_users():
    if not os.path.exists("users.json"):
        return {}
    with open("users.json", encoding="utf-8") as f:
        return json.load(f)


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        users = load_users()
        name = request.form["login"].strip()
        password = request.form["password"]
        if not name or len(password) < 6:
            error = "Логин жазыңыз, құпиясөз кемінде 6 таңба"
        elif request.form["action"] == "register":
            if name in users:
                error = "Бұл логин бос емес"
            else:
                users[name] = generate_password_hash(password)
                with open("users.json", "w", encoding="utf-8") as f:
                    json.dump(users, f)
                session["user"] = name
                return redirect("/")
        elif name in users and check_password_hash(users[name], password):
            session["user"] = name
            return redirect("/")
        else:
            error = "Логин немесе құпиясөз қате"
    return render_template("login.html", error=error)


@app.route("/", methods=["GET", "POST"])
def index():
    if "user" not in session:
        return redirect("/login")
    message = ""
    if request.method == "POST":
        text = request.form.get("number") or request.form.get("seat", "")
        number = int(text) if text.isdecimal() else 0
        message = select_seat(seats, number)
        if message == "Орын брондалды":
            message += f": №{number}, {ticket_price(number)} тг"
    return render_template("index.html", show=SHOW, seats=seats, user=session["user"], message=message)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
