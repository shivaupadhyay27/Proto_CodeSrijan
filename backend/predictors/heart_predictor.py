import os
import joblib
import pandas as pd

# -----------------------------
# Load model
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "heart", "heart_model.pkl")

model = joblib.load(MODEL_PATH)

features = ['age', 'chol', 'trestbps', 'thalach', 'cp']


# -----------------------------
# Core prediction function
# -----------------------------
def predict_heart_risk(data):

    input_df = pd.DataFrame([[
        data["age"],
        data["chol"],
        data["trestbps"],
        data["thalach"],
        data["cp"]
    ]], columns=features)

    prob = model.predict_proba(input_df)[0][1]
    pred = model.predict(input_df)[0]

    # -----------------------------
    # Risk Level
    # -----------------------------
    if prob >= 0.75:
        risk_level = "HIGH"
    elif prob >= 0.45:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    # -----------------------------
    # Key Reasons (your logic stays same idea)
    # -----------------------------
    reasons = []

    if data["chol"] > 240:
        reasons.append("High cholesterol level")

    if data["trestbps"] > 140:
        reasons.append("High blood pressure")

    if data["thalach"] < 140:
        reasons.append("Low maximum heart rate")

    if data["cp"] == 0:
        reasons.append("Severe chest pain type")

    if data["age"] > 55:
        reasons.append("Age-related risk factor")

    # -----------------------------
    # Advice Engine (NEW)
    # -----------------------------
    if risk_level == "HIGH":
        advice = "Immediate doctor consultation recommended. Adopt strict lifestyle changes."
    elif risk_level == "MEDIUM":
        advice = "Regular monitoring advised. Improve diet and physical activity."
    else:
        advice = "Maintain healthy lifestyle and routine checkups."

    # -----------------------------
    # FINAL REPORT FORMAT (FOR UI)
    # -----------------------------
    return {
        "disease": "Heart Disease",
        "risk_level": risk_level,
        "probability": round(float(prob * 100), 2),  # percentage format
        "key_reasons": reasons,
        "advice": advice
    }