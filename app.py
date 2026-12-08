
import os
from flask import Flask, render_template, request
import re

app = Flask(__name__, template_folder="docs")

def assess_password_strength(password):
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[ !@#$%^&*()_+\-=`~\[\]{};':\"\\|,.<>/?]", password) is None
    score = 5 - sum([length_error, digit_error, uppercase_error, lowercase_error, symbol_error])

    if score <= 2:
        strength = "Weak"
        color = "red"
    elif score == 3 or score == 4:
        strength = "Medium"
        color = "orange"
    else:
        strength = "Strong"
        color = "green"

    return strength, color, {
        "Length >= 8": not length_error,
        "Has Digit": not digit_error,
        "Has Uppercase": not uppercase_error,
        "Has Lowercase": not lowercase_error,
        "Has Special Symbol": not symbol_error
    }

@app.route("/", methods=["GET", "POST"])
def index():
    strength = None
    color = None
    checklist = {}
    password = ""
    if request.method == "POST":
        password = request.form["password"]
        strength, color, checklist = assess_password_strength(password)
    return render_template("index.html", strength=strength, color=color, checklist=checklist, password=password)

if __name__ == "__main__":
    # The Werkzeug debugger allows arbitrary code execution, so keep it off
    # unless explicitly enabled for local development (FLASK_DEBUG=1).
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
