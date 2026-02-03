def simple_risk_score(rainfall, temp):
    score = rainfall * 0.4 + temp * 0.6
    if score > 50:
        return "HIGH"
    elif score > 30:
        return "MEDIUM"
    return "LOW"
