import os
import joblib
import pandas as pd

# -----------------------------
# Load model
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "diabetes", "diabetes_model.pkl")

model = joblib.load(MODEL_PATH)

# Change features as per your training model
features = ['Glucose', 'BloodPressure', 'BMI', 'Age']


# -----------------------------
# Core prediction function
# -----------------------------
def predict_diabetes_risk(data):

    input_df = pd.DataFrame([[
        data["Glucose"],
        data["BMI"],
        data["Age"],
        data["BloodPressure"]
    ]], columns=features)

    prob = model.predict_proba(input_df)[0][1]
    pred = model.predict(input_df)[0]

    if prob >= 0.75:
        risk = "HIGH"
    elif prob >= 0.45:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "prediction": int(pred),
        "risk_probability": round(float(prob), 4),
        "risk_level": risk
    }