from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import json
import os

app = Flask(__name__)

STORAGE_FILE = os.path.join("storage", "data.json")

if not os.path.exists("storage"):
    os.makedirs("storage")

if not os.path.exists(STORAGE_FILE):
    with open(STORAGE_FILE, "w", encoding="utf-8") as f:
        json.dump({}, f)


def load_messages():
    with open(STORAGE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_message(username: str, message: str):
    data = load_messages()
    timestamp = str(datetime.now())
    data[timestamp] = {"username": username, "message": message}
    with open(STORAGE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)



@app.route("/")
def index():
    return render_template("index.html")


@app.route("/message", methods=["GET", "POST"])
def message():
    if request.method == "POST":
        username = request.form.get("username")
        msg = request.form.get("message")

        if username and msg:
            save_message(username, msg)
            return redirect(url_for("read"))

    return render_template("message.html")


@app.route("/read")
def read():
    data = load_messages()
    return render_template("read.html", messages=data)


@app.errorhandler(404)
def page_not_found(e):
    return render_template("error.html"), 404


if __name__ == "__main__":
    app.run(port=3000, debug=True)
