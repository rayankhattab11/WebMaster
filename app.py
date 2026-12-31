from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/lessons")
def lessons():
    return render_template("progress.html")

@app.route("/lesson1")
def lesson1():
    return render_template("lesson1.html")
