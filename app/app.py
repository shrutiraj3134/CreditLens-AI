from flask import Flask, render_template, request
import joblib
import pandas as pd
import numpy as np 
import os
import shap
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from flask import send_file
from datetime import datetime


app = Flask(__name__)

latest_report = {}

# =====================================================
# LOAD MODEL
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "credit_model.pkl")
FEATURE_PATH = os.path.join(BASE_DIR, "models", "feature_names.pkl")

model = joblib.load(MODEL_PATH)
feature_names = joblib.load(FEATURE_PATH)

explainer = shap.TreeExplainer(model)

# =====================================================
# HOME
# =====================================================

@app.route("/")
def home():
    return render_template("home.html")
    #return "<h1>Flask is Working!</h1>"


# =====================================================
# DASHBOARD
# =====================================================

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# =====================================================
# PREDICTION
# =====================================================

@app.route("/predict", methods=["POST"])
def predict():

    # ==========================
    # Get Form Data
    # ==========================

    data = {

        "RevolvingUtilizationOfUnsecuredLines": float(request.form["RevolvingUtilizationOfUnsecuredLines"]),

        "age": int(request.form["age"]),

        "NumberOfTime30-59DaysPastDueNotWorse": int(request.form["NumberOfTime30-59DaysPastDueNotWorse"]),

        "DebtRatio": float(request.form["DebtRatio"]),

        "MonthlyIncome": float(request.form["MonthlyIncome"]),

        "NumberOfOpenCreditLinesAndLoans": int(request.form["NumberOfOpenCreditLinesAndLoans"]),

        "NumberOfTimes90DaysLate": int(request.form["NumberOfTimes90DaysLate"]),

        "NumberRealEstateLoansOrLines": int(request.form["NumberRealEstateLoansOrLines"]),

        "NumberOfTime60-89DaysPastDueNotWorse": int(request.form["NumberOfTime60-89DaysPastDueNotWorse"]),

        "NumberOfDependents": float(request.form["NumberOfDependents"])

    }

    # ==========================
    # DataFrame
    # ==========================

    input_df = pd.DataFrame([data])

    input_df = input_df[feature_names]

    # ==========================
    # Prediction
    # ==========================

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0][1]

    probability = round(probability * 100, 2)
    
    confidence = max(probability, 100 - probability)

    confidence = round(confidence, 2)

    # ==========================
    # SHAP
    # ==========================
    
    shap_values = explainer.shap_values(input_df)

    if isinstance(shap_values, list):
        shap_values = shap_values[1]

        shap_values = shap_values[0]
        
        
        

    feature_labels = {

        "RevolvingUtilizationOfUnsecuredLines": "Credit Utilization",

        "DebtRatio": "Debt Ratio",

        "MonthlyIncome": "Monthly Income",

        "age": "Age",

        "NumberOfOpenCreditLinesAndLoans": "Open Credit Accounts",

        "NumberOfDependents": "Dependents",

        "NumberRealEstateLoansOrLines": "Real Estate Loans",

        "NumberOfTimes90DaysLate": "90+ Days Late Payments",

        "NumberOfTime30-59DaysPastDueNotWorse": "30-59 Days Late",

        "NumberOfTime60-89DaysPastDueNotWorse": "60-89 Days Late"

    }
# ==========================
# SHAP VALUES
# ==========================

    shap_values = explainer(input_df)

    values = np.abs(shap_values.values[0])

    feature_importance = []

    for feature, value in zip(feature_names, values):

        feature_importance.append({

            "feature": feature_labels.get(feature, feature),

            "impact": round(float(value), 4),

            "direction": "↑"

    })

    feature_importance = sorted(

    feature_importance,

    key=lambda x: x["impact"],

    reverse=True

)

    top_features = feature_importance[:5]

    # ==========================
    # Result
    # ==========================

    if prediction == 1:

        result = "HIGH RISK"

        color = "danger"

        recommendation = (
            "The applicant has a high probability of default. Manual review is recommended before loan approval."
        )

    else:

        result = "LOW RISK"

        color = "success"

        recommendation = (
            "The applicant has a low probability of default and is suitable for loan approval."
        )

    global latest_report

    latest_report = {

    "Generated On": datetime.now().strftime("%d-%m-%Y %I:%M %p"),

    "Prediction": result,

    "Probability": f"{probability}%",

    "Recommendation": recommendation,

    "Age": data["age"],

    "Monthly Income": data["MonthlyIncome"],

    "Debt Ratio": data["DebtRatio"],

    "Credit Utilization": data["RevolvingUtilizationOfUnsecuredLines"],

    "Open Credit Accounts": data["NumberOfOpenCreditLinesAndLoans"],

    "Dependents": data["NumberOfDependents"]

}
    

    # ==========================
    # Render
    # ==========================

    return render_template(

        "result.html",

        prediction=result,

        probability=probability,
        
        confidence=confidence,

        color=color,

        recommendation=recommendation,

        age=data["age"],

        income=data["MonthlyIncome"],

        debt=data["DebtRatio"],

        utilization=data["RevolvingUtilizationOfUnsecuredLines"],

        open_credit=data["NumberOfOpenCreditLinesAndLoans"],

        dependents=data["NumberOfDependents"],

        top_features=top_features

    )
    
@app.route("/download_report")
def download_report():

    pdf_path = "Credit_Risk_Report.pdf"

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph("<b>CreditLens AI</b>", styles["Title"])
    )

    elements.append(
        Paragraph("Credit Risk Assessment Report", styles["Heading2"])
    )

    elements.append(
        Paragraph("<br/>", styles["Normal"])
    )

    for key, value in latest_report.items():

        elements.append(

            Paragraph(

                f"<b>{key}:</b> {value}",

                styles["BodyText"]

            )

        )

    doc.build(elements)

    return send_file(

        pdf_path,

        as_attachment=True

    )
    
if __name__ == "__main__":
    app.run(debug=True)