from flask import Flask, render_template, request
import joblib
import mysql.connector
import numpy as np

app = Flask(__name__)

model = joblib.load("model/disease_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        features = [
            float(request.form["age"]),
            float(request.form["bp"]),
            float(request.form["glucose"]),
            float(request.form["bmi"])
        ]
        prediction = model.predict([features])[0]
    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
