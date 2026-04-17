def symptom_recommendation(symptoms):
    """
    symptoms = {
        "headache": bool,
        "fever": bool,
        "fatigue": bool,
        "chest_pain": bool,
        "shortness_of_breath": bool,
        "nausea": bool,
        "dizziness": bool,
        "back_pain": bool,
        "cough": bool,
        "weight_loss": bool,
        "joint_pain": bool,
        "sore_throat": bool
    }
    """

    heart_score = 0
    diabetes_score = 0
    reasons = []

    # -------------------------
    # HEART-RELATED SYMPTOMS
    # -------------------------
    if symptoms["chest_pain"]:
        heart_score += 3
        reasons.append("Chest pain")

    if symptoms["shortness_of_breath"]:
        heart_score += 3
        reasons.append("Shortness of breath")

    if symptoms["fatigue"]:
        heart_score += 1

    if symptoms["dizziness"]:
        heart_score += 2
        reasons.append("Dizziness")

    # -------------------------
    # DIABETES-RELATED SIGNALS (indirect symptoms)
    # -------------------------
    if symptoms["fatigue"]:
        diabetes_score += 2

    if symptoms["weight_loss"]:
        diabetes_score += 2
        reasons.append("Unexplained weight loss")

    if symptoms["frequent_urination"] if "frequent_urination" in symptoms else False:
        diabetes_score += 3

    # -------------------------
    # GENERAL INFLAMMATORY SYMPTOMS
    # -------------------------
    if symptoms["fever"]:
        reasons.append("Fever")

    if symptoms["cough"]:
        reasons.append("Cough")

    # -------------------------
    # DECISION LOGIC
    # -------------------------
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