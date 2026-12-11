from flask import flask
app = Flask(__name__)
@app.route("/home")
  def show_page:
    return render_template("index.html")
@app.route("/lessons")
def show_page:
  return render_template("progress.html")
