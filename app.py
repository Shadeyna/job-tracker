from flask import Flask, render_template
from db import init_db, get_all_applications

app = Flask(__name__)
init_db()

@app.route("/")
def home():
    applications = get_all_applications()
    return render_template("index.html", applications=applications)


if __name__ == "__main__":
    app.run(debug=True)