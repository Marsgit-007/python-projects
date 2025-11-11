from flask import Flask, render_template, request, send_file
from sqlalchemy import func
from sqlalchemy.sql.expression import table
from werkzeug.utils import secure_filename
import pandas
from longlat import *


cmdataweb = Flask(__name__)


@cmdataweb.route("/")
def index():
    return render_template("index.html")


@cmdataweb.route("/success", methods=["POST"])
def success():
    global file
    if request.method == "POST":
        file = request.files["file"]
        file.save(secure_filename("uploaded" + file.filename))
        try:
            df = pandas.read_csv("uploaded" + file.filename)
        except:
            return render_template("index.html", table = "please attach a csv file with column named Address or address")
        print(len(df.columns))
        df["Latitude"] = "hello"
        df["Longitude"] = "yo"
        print(df)

        m = 0

        for x in range(len(df.columns)):
            if df.columns[x] == "address":
                df = df.rename(columns={"address": "Address"})
            else:
                m = m + 1
        if m == len(df.columns):
            return render_template(
                "index.html",
                table="Sorry, please include a csv file with an address column",
            )

        for i in range(len(df["Address"])):
            if df["Address"][i] == df["Address"][i]:
                df["Latitude"][i] = lat(df["Address"][i])
                df["Longitude"][i] = long(df["Address"][i])

        df.to_csv("new_file.csv", index=None)
        return render_template("index.html", btn="download.html", table=df.to_html())


@cmdataweb.route("/download")
def download():
    return send_file(
        "new_file.csv",
        attachment_filename="yourfile.csv",
        as_attachment=True,
    )


if __name__ == "__main__":
    cmdataweb.debug = True
    cmdataweb.run()