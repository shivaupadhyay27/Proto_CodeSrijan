from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def symptom_recommendation(symptoms):
    heart_score = 0
    diabetes_score = 0
    reasons = []

    if symptoms.get("chest_pain"):
        heart_score += 3
        reasons.append("Chest pain")
    if symptoms.get("shortness_of_breath"):
        heart_score += 3
        reasons.append("Shortness of breath")
    if symptoms.get("fatigue"):
        heart_score += 1
        diabetes_score += 2
    if symptoms.get("dizziness"):
        heart_score += 2
        reasons.append("Dizziness")
    if symptoms.get("weight_loss"):
        diabetes_score += 2
        reasons.append("Weight loss")
    if symptoms.get("fever"):
        reasons.append("Fever")
    if symptoms.get("cough"):
        reasons.append("Cough")

    recommendations = []
    if heart_score >= 3:
        recommendations.append("Heart Disease Check")
    if diabetes_score >= 3:
        recommendations.append("Diabetes Check")
    if not recommendations:
        recommendations = ["General Health Checkup"]

    return {
        "recommended_checks": recommendations,
        "heart_score": heart_score,
        "diabetes_score": diabetes_score,
        "reasons": list(set(reasons))
    }

@app.route("/predict/symptoms", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        symptoms_data = data.get("symptoms", {})
        result = symptom_recommendation(symptoms_data)
        print(f"Received Symptoms: {symptoms_data}")
        print(f"Sending Result: {result}")
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)