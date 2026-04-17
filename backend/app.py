from flask import Flask, request, jsonify
from heart_predictor import predict_heart_risk
#from predictors.diabetes_predictor import predict_diabetes_risk

app = Flask(__name__)

# -----------------------------
# Health Check Route
# -----------------------------
@app.route("/")
def home():
    return jsonify({
        "message": "Health Risk Prediction API is running"
    })


# -----------------------------
# Heart Disease Prediction API
# -----------------------------
@app.route("/predict/heart", methods=["POST"])
def predict_heart():

    data = request.get_json()

    try:
        result = predict_heart_risk(data)
        return jsonify(result)

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400


# -----------------------------
# Diabetes Prediction API
# -----------------------------
'''@app.route("/predict/diabetes", methods=["POST"])
def predict_diabetes():

    data = request.get_json()

    try:
        result = predict_diabetes_risk(data)
        return jsonify(result)

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400

'''
# -----------------------------
# Run Server
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)