"""
VitalCheck — Backend API
========================
Flask REST API with rule-based risk scoring for Diabetes and Heart Disease.

HOW TO RUN
----------
1. Install dependencies:
   pip install flask flask-cors

2. Run the server:
   python app.py

3. API will be available at:
   http://localhost:5000

ENDPOINTS
---------
  POST /predict/diabetes   — Diabetes risk prediction
  POST /predict/heart      — Heart disease risk prediction
  GET  /health             — Health check
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import math

app = Flask(__name__)

# Allow all origins (for development). In production, replace "*" with your frontend domain.
CORS(app, resources={r"/*": {"origins": "*"}})


# ─────────────────────────────────────────────
#  HELPER UTILITIES
# ─────────────────────────────────────────────

def clamp(value, lo, hi):
    """Clamp a number between lo and hi."""
    return max(lo, min(hi, value))


def sigmoid(x):
    """Sigmoid function — converts a raw score to a 0-1 probability."""
    return 1 / (1 + math.exp(-x))


def score_to_probability(score, max_score):
    """
    Convert a raw additive score into a probability in [0, 1].
    Uses a sigmoid centered at 40% of the max score.
    """
    centered = (score / max_score - 0.4) * 10
    return clamp(sigmoid(centered), 0.02, 0.97)


def probability_to_risk_level(prob):
    """Map a probability to a Low / Moderate / High label."""
    if prob < 0.35:
        return "Low"
    elif prob < 0.65:
        return "Moderate"
    else:
        return "High"


MESSAGES = {
    "Low": (
        "Your inputs suggest a relatively low risk. Maintain a balanced diet, "
        "regular physical activity, and routine check-ups to keep it that way."
    ),
    "Moderate": (
        "Some risk factors were detected. Consider discussing these results with "
        "a healthcare provider for a more thorough evaluation and personalised advice."
    ),
    "High": (
        "Multiple significant risk factors were detected. We strongly recommend "
        "consulting a qualified doctor promptly for a professional assessment and "
        "appropriate next steps."
    ),
}


def build_response(score, max_score):
    """Build the standard JSON response from a raw score."""
    probability = score_to_probability(score, max_score)
    risk_level  = probability_to_risk_level(probability)
    return {
        "risk_level":  risk_level,
        "probability": round(probability, 4),
        "score":       score,
        "max_score":   max_score,
        "message":     MESSAGES[risk_level],
    }


# ─────────────────────────────────────────────
#  DIABETES SCORING
# ─────────────────────────────────────────────

def score_diabetes(data: dict) -> int:
    """
    Rule-based diabetes risk scoring.
    Maximum possible score: 16
    """
    score = 0

    # Glucose (most important factor)
    glucose = float(data.get("glucose", 0))
    if glucose >= 200:
        score += 5
    elif glucose >= 140:
        score += 3
    elif glucose >= 100:
        score += 1

    # BMI
    bmi = float(data.get("bmi", 0))
    if bmi >= 35:
        score += 3
    elif bmi >= 30:
        score += 2
    elif bmi >= 25:
        score += 1

    # Age
    age = int(data.get("age", 0))
    if age >= 60:
        score += 2
    elif age >= 45:
        score += 1

    # Blood pressure
    bp = float(data.get("blood_pressure", 0))
    if bp >= 100:
        score += 1

    # Smoking
    smoking = str(data.get("smoking", "")).lower()
    if "current" in smoking:
        score += 1

    # Genetic / family history
    genetic = str(data.get("genetic_history", "")).lower()
    if "both" in genetic:
        score += 2
    elif "one" in genetic:
        score += 1

    # Medical history
    medical = str(data.get("medical_history", "")).lower()
    if "pcos" in medical or "obesity" in medical:
        score += 1
    if "hypertension" in medical:
        score += 1

    # Optional: insulin level
    insulin = data.get("insulin")
    if insulin is not None:
        insulin = float(insulin)
        if insulin > 200:
            score += 1

    # Optional: diabetes pedigree function
    dpf = data.get("dpf")
    if dpf is not None:
        dpf = float(dpf)
        if dpf > 1.0:
            score += 1
        elif dpf > 0.5:
            score += 0  # neutral

    # Optional: activity level reduces risk
    activity = data.get("activity")
    if activity is not None:
        activity = int(activity)
        if activity == 3:
            score = max(0, score - 1)  # very active

    return score


# ─────────────────────────────────────────────
#  HEART DISEASE SCORING
# ─────────────────────────────────────────────

def score_heart(data: dict) -> int:
    """
    Rule-based heart disease risk scoring.
    Maximum possible score: 18
    """
    score = 0

    # Age
    age = int(data.get("age", 0))
    if age >= 65:
        score += 3
    elif age >= 55:
        score += 2
    elif age >= 45:
        score += 1

    # Cholesterol
    chol = float(data.get("cholesterol", 0))
    if chol >= 280:
        score += 3
    elif chol >= 240:
        score += 2
    elif chol >= 200:
        score += 1

    # Blood pressure
    bp = float(data.get("blood_pressure", 0))
    if bp >= 160:
        score += 2
    elif bp >= 140:
        score += 1

    # Max heart rate (lower tmax → higher risk)
    hr = float(data.get("max_heart_rate", 200))
    if hr < 120:
        score += 2
    elif hr < 150:
        score += 1

    # Chest pain type (0 = typical angina = highest risk, 3 = asymptomatic = lowest)
    cp = int(data.get("chest_pain_type", 3))
    cp_score_map = {0: 3, 1: 1, 2: 1, 3: 0}
    score += cp_score_map.get(cp, 0)

    # Smoking
    smoking = str(data.get("smoking", "")).lower()
    if "current" in smoking:
        score += 2
    elif "former" in smoking:
        score += 1

    # Genetic / family history
    genetic = str(data.get("genetic_history", "")).lower()
    if "both" in genetic:
        score += 2
    elif "one" in genetic:
        score += 1

    # Medical history
    medical = str(data.get("medical_history", "")).lower()
    if "prior heart" in medical:
        score += 2
    if "diabetes" in medical:
        score += 1
    if "hypertension" in medical:
        score += 1

    # Optional: exercise-induced angina
    exang = data.get("exercise_angina")
    if exang == 1:
        score += 1

    # Optional: fasting blood sugar
    fbs = data.get("fasting_bs")
    if fbs == 1:
        score += 1

    # Optional: ST depression
    st = data.get("st_depression")
    if st is not None:
        st = float(st)
        if st >= 3.0:
            score += 1

    # Optional: activity level reduces risk
    activity = data.get("activity")
    if activity is not None:
        activity = int(activity)
        if activity == 3:
            score = max(0, score - 1)

    return score


# ─────────────────────────────────────────────
#  VALIDATION HELPERS
# ─────────────────────────────────────────────

def require_fields(data, fields):
    """Return a list of missing field names."""
    missing = []
    for f in fields:
        val = data.get(f)
        if val is None or str(val).strip() == "":
            missing.append(f)
    return missing


# ─────────────────────────────────────────────
#  ROUTES
# ─────────────────────────────────────────────

@app.route("/health", methods=["GET"])
def health_check():
    """Simple health-check endpoint."""
    return jsonify({"status": "ok", "service": "VitalCheck API"}), 200


@app.route("/predict/diabetes", methods=["POST"])
def predict_diabetes():
    """
    Predict diabetes risk.

    Required fields: glucose, bmi, age, blood_pressure
    Optional fields: smoking, medical_history, genetic_history,
                     insulin, skin_thickness, dpf, pregnancies,
                     activity, notes
    """
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be valid JSON."}), 400

    missing = require_fields(data, ["glucose", "bmi", "age", "blood_pressure"])
    if missing:
        return jsonify({
            "error": f"Missing required fields: {', '.join(missing)}"
        }), 422

    try:
        score    = score_diabetes(data)
        max_score = 16
        response = build_response(score, max_score)
        response["type"] = "diabetes"
        return jsonify(response), 200
    except (ValueError, TypeError) as e:
        return jsonify({"error": f"Invalid input value: {str(e)}"}), 422


@app.route("/predict/heart", methods=["POST"])
def predict_heart():
    """
    Predict heart disease risk.

    Required fields: age, cholesterol, blood_pressure, max_heart_rate, chest_pain_type
    Optional fields: smoking, medical_history, genetic_history,
                     fasting_bs, exercise_angina, resting_ecg,
                     st_depression, bmi, sex, activity, notes
    """
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be valid JSON."}), 400

    missing = require_fields(data, ["age", "cholesterol", "blood_pressure", "max_heart_rate", "chest_pain_type"])
    if missing:
        return jsonify({
            "error": f"Missing required fields: {', '.join(missing)}"
        }), 422

    try:
        score     = score_heart(data)
        max_score = 18
        response  = build_response(score, max_score)
        response["type"] = "heart"
        return jsonify(response), 200
    except (ValueError, TypeError) as e:
        return jsonify({"error": f"Invalid input value: {str(e)}"}), 422


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("  VitalCheck API — Starting server")
    print("  URL: http://localhost:5000")
    print("  Endpoints:")
    print("    GET  /health")
    print("    POST /predict/diabetes")
    print("    POST /predict/heart")
    print("=" * 50)
    app.run(debug=True, host="0.0.0.0", port=5000)