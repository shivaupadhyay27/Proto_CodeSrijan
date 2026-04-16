import joblib
import pandas as pd

# Load model
model = joblib.load("diabetes_model.pkl")

features = ['Pregnancies', 'Glucose', 'BloodPressure', 'BMI', 'Age']


# -----------------------------
# Core prediction function
# -----------------------------
def predict(data):

    input_df = pd.DataFrame([[
        data["Pregnancies"],
        data["Glucose"],
        data["BloodPressure"],
        data["BMI"],
        data["Age"]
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