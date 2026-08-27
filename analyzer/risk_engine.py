def calculate_risk(result):

    score = 0

    # No HTTPS
    if not result["https"]:
        score += 20

    # IP address used
    if result["ip_address"]:
        score += 30

    # Very long URL
    if result["long_url"]:
        score += 10

    # @ symbol
    if result["at_symbol"]:
        score += 15

    # Too many subdomains
    if result["subdomains"] > 3:
        score += 10

    # Suspicious keywords
    score += len(result["suspicious_keywords"]) * 5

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


def get_url_explanations(result):

    explanations = []

    if not result["https"]:
        explanations.append(
            "The URL does not use HTTPS."
        )

    if result["ip_address"]:
        explanations.append(
            "The URL uses an IP address instead of a domain name."
        )

    if result["long_url"]:
        explanations.append(
            "The URL is unusually long."
        )

    if result["at_symbol"]:
        explanations.append(
            "The URL contains an @ symbol, which can be used to disguise the actual destination."
        )

    if result["subdomains"] > 3:
        explanations.append(
            "The URL contains an unusually large number of subdomains."
        )

    for keyword in result["suspicious_keywords"]:
        explanations.append(
            "Suspicious keyword detected: " + keyword
        )

    if not explanations:
        explanations.append(
            "No major suspicious indicators were detected."
        )

    return explanations