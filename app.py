from flask import Flask, render_template, request, redirect, url_for
from db import init_db, get_all_applications, add_application, delete_application

app = Flask(__name__)
init_db()

@app.route("/")
def home():
    applications = get_all_applications()
    return render_template("index.html", applications=applications)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":  # form was submitted
        add_application(
            request.form["company"], # reads value from form field
            request.form["role"],
            request.form["job_type"],
            request.form["status"],
            request.form["date_applied"],
            request.form["application_deadline"],
            request.form["location"],
            request.form["link"],
            request.form["notes"],
        )
        return redirect(url_for("home"))
    return render_template("add.html")

@app.route("/delete/<int:app_id>", methods=["POST"])
def delete(app_id):
    delete_application(app_id)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)