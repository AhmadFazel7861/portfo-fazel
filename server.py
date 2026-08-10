from flask import Flask, render_template, request, redirect
import csv

app = Flask(__name__)
print(__name__)

@app.route("/")
def root():
    return render_template("index.html")

@app.route("/index.html")
def home():
    return render_template("index.html")

@app.route("/screenlight.html")
def screenlight():
    return render_template("screenlight.html")

@app.route("/office.html")
def office():
    return render_template("office.html")

@app.route("/bot.html")
def bot():
    return render_template("bot.html")

@app.route("/password.html")
def password():
    return render_template("password.html")

@app.route("/agency.html")
def agency():
    return render_template("agency.html")

@app.route("/jarvis.html")
def jarvis():
    return render_template("jarvis.html")

@app.route("/clinic.html")
def clinic():
    return render_template("clinic.html")

@app.route("/portal.html")
def portal():
    return render_template("portal.html")

@app.route("/portfo1.html")
def portfo1():
    return render_template("portfo1.html")

@app.route("/portfo2.html")
def portfo2():
    return render_template("portfo2.html")

@app.route("/portfo3.html")
def portfo3():
    return render_template("portfo3.html")

@app.route("/resturant.html")
def resturant():
    return render_template("resturant.html")

@app.route("/ui.html")
def ui():
    return render_template("ui.html")

@app.route("/vendor.html")
def vendor():
    return render_template("vendor.html")


@app.route("/portfolio-details.html")
def portfoliodetails():
    return render_template("portfolio-details.html")

@app.route("/essay.html")
def essay():
    return render_template("essay.html")

@app.route("/supermarketdb.html")
def supermarketdb():
    return render_template("supermarketdb.html")
@app.route("/yangera-school.html")
def yangera_school():
    return render_template("yangera-school.html")
@app.route("/yangera-db.html")
def yangera_db():
    return render_template("yangera-db.html")
@app.route("/yangera-workspace.html")
def yangera_workspace():
    return render_template("yangera-workspace.html")

