from flask import Flask, render_template, request

from predictor import predict_parameters
from engine import calculate_LSI, larson_index, evaluate_risks, treatment_plan

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    COC = float(request.form["COC"])
    pH = float(request.form["pH"])
    calcium = float(request.form["calcium"])
    alkalinity = float(request.form["alkalinity"])
    silica = float(request.form["silica"])
    temperature = float(request.form["temperature"])
    ORP = float(request.form["ORP"])
    turbidity = float(request.form["turbidity"])


    pred = predict_parameters(COC, pH, calcium, alkalinity, silica)

    chloride = pred["chloride"]
    sulfate = pred["sulfate"]
    TDS = pred["TDS"]

    LSI = calculate_LSI(pH, TDS, temperature, calcium, alkalinity)

    Larson = larson_index(chloride, sulfate, alkalinity)


    data = {
        "LSI": LSI,
        "Larson": Larson,
        "silica": silica,
        "ORP": ORP,
        "turbidity": turbidity
    }


    risks = evaluate_risks(data)

    treatment = treatment_plan(data)


    return render_template(
        "index.html",
        prediction=pred,
        LSI=LSI,
        Larson=Larson,
        risks=risks,
        treatment=treatment
    )

import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Use Render's assigned port
    app.run(host="0.0.0.0", port=port, debug=False)