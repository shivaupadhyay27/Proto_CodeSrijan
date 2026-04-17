from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

from decision_layer import symptom_recommendation

app = Flask(__name__)

# CORS for React
CORS(app, resources={r"/*": {"origins": "http://localhost:5173"}})

# -------------------------
# LOAD ML MODELS (once)
# -------------------------
heart_model = joblib.load("heart_model.pkl")
diabetes_model = joblib.load("diabetes_model.pkl")


@app.route("/predict/symptoms", methods=["POST"])
def predict_symptoms():
    try:
        data = request.get_json()

        symptoms = data.get("symptoms", {})
        run_ml = data.get("run_ml", False)

        # -------------------------
        # RULE-BASED SYSTEM
        # -------------------------
        rule_result = symptom_recommendation(symptoms)

        response = {
            "rule_based": rule_result
        }

        # -------------------------
        # ML MODELS (ONLY IF USER WANTS)
        # -------------------------
        if run_ml:

            # IMPORTANT: match training feature order
            feature_vector = [[
                int(symptoms.get("chest_pain", False)),
                int(symptoms.get("shortness_of_breath", False)),
                int(symptoms.get("fatigue", False)),
                int(symptoms.get("dizziness", False)),
                int(symptoms.get("weight_loss", False)),
                int(symptoms.get("fever", False)),
                int(symptoms.get("cough", False))
            ]]

            heart_result = heart_model.predict(feature_vector)[0]
            diabetes_result = diabetes_model.predict(feature_vector)[0]

            response["ml_prediction"] = {
                "heart_disease_risk": int(heart_result),
                "diabetes_risk": int(diabetes_result)
            }

        return jsonify(response)

    except Exception as e:
        return jsonify({
            "error": "Server error",
            "message": str(e)
        }), 500


@app.route("/")
def home():
    return jsonify({"status": "Backend running"})


if __name__ == "__main__":
    app.run(debug=True)