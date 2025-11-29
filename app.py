from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def Login():
   return render_template('Login.html')

@app.route("/submit", methods=["POSt"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == "rish123" and password == "pass":
        return render_template("Welcome.html", name = username)
    
    else:
        return "Invalid credentials"
    