from urllib.parse import urlparse
import ipaddress


def analyze_url(url):

    result = {
        "https": False,
        "ip_address": False,
        "long_url": False,
        "at_symbol": False,
        "subdomains": 0,
        "suspicious_keywords": []
    }

    parsed_url = urlparse(url)

    # Check HTTPS
    if parsed_url.scheme == "https":
        result["https"] = True

    # Check URL length
    if len(url) > 100:
        result["long_url"] = True

    # Check IP address
    try:
        ipaddress.ip_address(parsed_url.hostname)
        result["ip_address"] = True
    except:
        pass

    # Check @ symbol
    if "@" in url:
        result["at_symbol"] = True

    # Count subdomains
    if parsed_url.hostname:
        parts = parsed_url.hostname.split(".")

        if len(parts) > 2:
            result["subdomains"] = len(parts) - 2

    # Check suspicious keywords
    keywords = [
        "login",
        "verify",
        "password",
        "account",
        "update",
        "confirm"
    ]

    for word in keywords:

        if word in url.lower():
            result["suspicious_keywords"].append(word)

    return result