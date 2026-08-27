def analyze_email(email):

    result = {
        "urgent_words": [],
        "sensitive_words": [],
        "suspicious_words": [],
        "has_link": False
    }

    urgent_words = [
        "urgent",
        "immediately",
        "action required",
        "account suspended",
        "act now"
    ]

    sensitive_words = [
        "password",
        "otp",
        "credit card",
        "bank account",
        "pin",
        "login"
    ]

    suspicious_words = [
        "verify your account",
        "confirm your account",
        "click here",
        "claim now",
        "winner",
        "prize"
    ]

    email_lower = email.lower()

    # Check urgent words
    for word in urgent_words:
        if word in email_lower:
            result["urgent_words"].append(word)

    # Check sensitive information requests
    for word in sensitive_words:
        if word in email_lower:
            result["sensitive_words"].append(word)

    # Check suspicious phrases
    for word in suspicious_words:
        if word in email_lower:
            result["suspicious_words"].append(word)

    # Check for links
    if "http://" in email_lower or "https://" in email_lower:
        result["has_link"] = True

    return result