from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

@app.route('/')
def ru_redirect():
    return redirect(url_for('ru'))

@app.route("/ru")
def ru():
    return render_template("ru.html")

@app.route("/en")
def en():
    return render_template("en.html")