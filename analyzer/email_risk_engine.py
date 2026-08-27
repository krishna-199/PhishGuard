def calculate_email_risk(result):

    score = 0

    # Urgent words
    score += len(result["urgent_words"]) * 10

    # Sensitive information
    score += len(result["sensitive_words"]) * 15

    # Suspicious phrases
    score += len(result["suspicious_words"]) * 10

    # Link detected
    if result["has_link"]:
        score += 10

    if score > 100:
        score = 100

    if score <= 30:
        level = "LOW"
    elif score <= 60:
        level = "MEDIUM"
    elif score <= 80:
        level = "HIGH"
    else:
        level = "CRITICAL"

    return score, level


def get_email_explanations(result):

    explanations = []

    for word in result["urgent_words"]:
        explanations.append(
            "Urgent or threatening language detected: " + word
        )

    for word in result["sensitive_words"]:
        explanations.append(
            "Request involving sensitive information detected: " + word
        )

    for phrase in result["suspicious_words"]:
        explanations.append(
            "Suspicious phishing phrase detected: " + phrase
        )

    if result["has_link"]:
        explanations.append(
            "The email contains a web link."
        )

    if not explanations:
        explanations.append(
            "No major phishing indicators were detected."
        )

    return explanations