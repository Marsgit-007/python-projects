from flask import Flask, render_template, request, send_file
from flask_sqlalchemy import SQLAlchemy
from send_email import send_email
from sqlalchemy import func
from werkzeug.utils import secure_filename


cmdataweb = Flask(__name__)
cmdataweb.config[
    "SQLALCHEMY_DATABASE_URI"
] = "postgres://qmnijmmmibznki:0f0179d9c54fc806d2b1571a6c8d418f02de62fdb743e8c835edbfe85a941d81@ec2-52-44-31-100.compute-1.amazonaws.com:5432/dfttmf1l13f1ml?sslmode=require"
db = SQLAlchemy(cmdataweb)


class Data(db.Model):
    __tablename__ = "data"
    id = db.Column(db.Integer, primary_key=True)
    email_ = db.Column(db.String(120), unique=True)
    height_ = db.Column(db.Integer) 

    def __init__(self, email_, height_):
        self.email_ = email_
        self.height_ = height_


@cmdataweb.route("/")
def index():
    return render_template("index.html")


@cmdataweb.route("/success", methods=["POST"])
def success():
    global file
    if request.method == "POST":
        file = request.files["file"]
        file.save(secure_filename("uploaded"+file.filename))
        with open("uploaded"+file.filename,"a") as f:
            f.write("This was added later!")
        print(file)
        print(type(file))
        return render_template("index.html", btn = "download.html")


@cmdataweb.route("/download")
def download():
    return send_file("uploaded"+file.filename, attachment_filename="yourfile.csv", as_attachment=True)


if __name__ == "__main__":
    cmdataweb.debug = True
    cmdataweb.run()