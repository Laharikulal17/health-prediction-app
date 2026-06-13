def generate_remark(prediction):

    if prediction == "High Risk":
        return (
            "AI analysis indicates elevated health risk. "
            "Medical consultation recommended."
        )

    elif prediction == "Moderate Risk":
        return (
            "AI analysis suggests moderate health risk. "
            "Lifestyle monitoring is recommended."
        )

    return (
        "AI analysis indicates low health risk. "
        "Maintain healthy habits."
    )