from urllib.parse import urlparse


def validate_url(url):

    if not url or not url.strip():
        return False, "Please enter a URL."

    url = url.strip()

    if len(url) > 2048:
        return False, "URL is too long."

    parsed = urlparse(url)

    if parsed.scheme not in ["http", "https"]:
        return False, "URL must start with http:// or https://"

    if not parsed.netloc:
        return False, "Please enter a valid URL."

    return True, ""


def validate_email(email):

    if not email or not email.strip():
        return False, "Please enter an email message."

    email = email.strip()

    if len(email) > 10000:
        return False, "Email content is too long."

    return True, ""