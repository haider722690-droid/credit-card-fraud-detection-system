import numpy as np
import joblib
from flask import Flask, render_template, request

app = Flask(__name__)

# Load trained model
model = joblib.load("fraud_model.pkl")


# ---------------- HOME PAGE ----------------
@app.route("/")
def home():
    return render_template("home.html")


# ---------------- PREDICTION PAGE ----------------
@app.route("/predict_page")
def predict_page():
    return render_template("index.html")


# ---------------- PREDICT FUNCTION ----------------
@app.route("/predict", methods=["POST"])
def predict():

    Time = float(request.form["Time"])
    V1 = float(request.form["V1"])
    V2 = float(request.form["V2"])
    V3 = float(request.form["V3"])
    V4 = float(request.form["V4"])
    V5 = float(request.form["V5"])
    V6 = float(request.form["V6"])
    V7 = float(request.form["V7"])
    V8 = float(request.form["V8"])
    V9 = float(request.form["V9"])
    V10 = float(request.form["V10"])
    Amount = float(request.form["Amount"])

    features = np.array([[Time, V1, V2, V3, V4, V5, V6, V7, V8, V9, V10, Amount]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        result = "Fraud Transaction Detected"
    else:
        result = "Normal Transaction"

    return render_template("index.html", prediction_text=result)


# ---------------- CHARTS PAGE ----------------
@app.route("/charts")
def charts():
    return render_template("charts.html")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)