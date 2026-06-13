def predict_health_risk(glucose, haemoglobin, cholesterol):

    score = 0

    if glucose > 140:
        score += 1

    if cholesterol > 220:
        score += 1

    if haemoglobin < 12:
        score += 1

    if score == 0:
        return "Low Risk"

    if score == 1:
        return "Moderate Risk"

    return "High Risk"