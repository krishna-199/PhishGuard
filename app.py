from flask import Flask, render_template, request, send_file

from analyzer.url_analyzer import analyze_url
from analyzer.risk_engine import calculate_risk, get_url_explanations

from analyzer.email_analyzer import analyze_email
from analyzer.email_risk_engine import calculate_email_risk, get_email_explanations

from database import create_database, save_scan, get_scans, get_statistics

from pdf_report import generate_url_report, generate_email_report

from validator import validate_url, validate_email

from datetime import datetime


app = Flask(__name__)

create_database()

@app.after_request
def add_security_headers(response):

    response.headers["X-Content-Type-Options"] = "nosniff"

    response.headers["X-Frame-Options"] = "SAMEORIGIN"

    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "style-src 'self' 'unsafe-inline'; "
        "script-src 'self'; "
        "img-src 'self' data:;"
    )

    return response


# --------------------------------
# URL SCANNER
# --------------------------------

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    score = None
    level = None
    url = ""
    explanations = []
    error = None

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        valid, error_message = validate_url(url)

        if not valid:

            error = error_message

        else:

            result = analyze_url(url)

            score, level = calculate_risk(result)

            explanations = get_url_explanations(result)

            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            save_scan(
                "URL",
                url,
                score,
                level,
                date
            )

    return render_template(
        "index.html",
        result=result,
        score=score,
        level=level,
        url=url,
        explanations=explanations,
        error=error
    )


# --------------------------------
# EMAIL ANALYZER
# --------------------------------

@app.route("/email", methods=["GET", "POST"])
def email():

    result = None
    score = None
    level = None
    email_text = ""
    explanations = []
    error = None

    if request.method == "POST":

        email_text = request.form.get("email", "").strip()

        valid, error_message = validate_email(email_text)

        if not valid:

            error = error_message

        else:

            result = analyze_email(email_text)

            score, level = calculate_email_risk(result)

            explanations = get_email_explanations(result)

            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            save_scan(
                "EMAIL",
                email_text,
                score,
                level,
                date
            )

    return render_template(
        "email.html",
        result=result,
        score=score,
        level=level,
        email_text=email_text,
        explanations=explanations,
        error=error
    )


# --------------------------------
# SCAN HISTORY
# --------------------------------

@app.route("/history")
def history():

    scans = get_scans()

    return render_template(
        "history.html",
        scans=scans
    )


# --------------------------------
# DASHBOARD
# --------------------------------

@app.route("/dashboard")
def dashboard():

    total_scans, high_risk, medium_risk, low_risk = get_statistics()

    scans = get_scans()

    return render_template(
        "dashboard.html",
        total_scans=total_scans,
        high_risk=high_risk,
        medium_risk=medium_risk,
        low_risk=low_risk,
        scans=scans
    )


# --------------------------------
# GENERATE URL PDF REPORT
# --------------------------------

@app.route("/generate-report", methods=["POST"])
def generate_report():

    url = request.form.get("url", "").strip()

    valid, error_message = validate_url(url)

    if not valid:

        return error_message, 400

    result = analyze_url(url)

    score, level = calculate_risk(result)

    explanations = get_url_explanations(result)

    filename = generate_url_report(
        url,
        score,
        level,
        result,
        explanations
    )

    return send_file(
        filename,
        as_attachment=True,
        download_name="PhishGuard_Security_Report.pdf"
    )


# --------------------------------
# GENERATE EMAIL PDF REPORT
# --------------------------------

@app.route("/generate-email-report", methods=["POST"])
def generate_email_report_route():

    email_text = request.form.get("email", "").strip()

    valid, error_message = validate_email(email_text)

    if not valid:

        return error_message, 400

    result = analyze_email(email_text)

    score, level = calculate_email_risk(result)

    explanations = get_email_explanations(result)

    filename = generate_email_report(
        email_text,
        score,
        level,
        result,
        explanations
    )

    return send_file(
        filename,
        as_attachment=True,
        download_name="PhishGuard_Email_Security_Report.pdf"
    )


# --------------------------------
# START APPLICATION
# --------------------------------



@app.errorhandler(404)
def page_not_found(error):

    return render_template(
        "error.html",
        message="The requested page was not found."
    ), 404


@app.errorhandler(500)
def internal_server_error(error):

    return render_template(
        "error.html",
        message="An internal error occurred. Please try again."
    ), 500


if __name__ == "__main__":

    app.run(debug=False)