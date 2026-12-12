from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask is working!"

@app.route("/lessons")
def lessons():
    return render_template("progress.html")
