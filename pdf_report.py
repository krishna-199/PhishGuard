from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.units import inch
from datetime import datetime
import os


def generate_url_report(url, score, level, result, explanations):

    os.makedirs("reports", exist_ok=True)

    filename = "reports/phishguard_url_report.pdf"

    document = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=24,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        "SubtitleStyle",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=11,
        spaceAfter=25
    )

    heading_style = ParagraphStyle(
        "HeadingStyle",
        parent=styles["Heading2"],
        spaceBefore=15,
        spaceAfter=10
    )

    story = []

    # Title
    story.append(
        Paragraph("PHISHGUARD", title_style)
    )

    story.append(
        Paragraph(
            "Phishing Detection & Security Analysis Report",
            subtitle_style
        )
    )

    # Scan information
    story.append(
        Paragraph("Scan Information", heading_style)
    )

    scan_data = [
        ["Scanned URL", url],
        ["Risk Score", f"{score}/100"],
        ["Risk Level", level],
        [
            "Scan Date",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ]
    ]

    scan_table = Table(
        scan_data,
        colWidths=[1.5 * inch, 4.8 * inch]
    )

    scan_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ])
    )

    story.append(scan_table)

    # Indicators
    story.append(
        Paragraph("Detected Security Indicators", heading_style)
    )

    indicator_data = [
        ["Indicator", "Result"],
        ["HTTPS", "Enabled" if result["https"] else "Not Used"],
        [
            "IP Address",
            "Detected" if result["ip_address"] else "Not Detected"
        ],
        [
            "Long URL",
            "Detected" if result["long_url"] else "Normal"
        ],
        [
            "@ Symbol",
            "Detected" if result["at_symbol"] else "Not Detected"
        ],
        ["Subdomains", str(result["subdomains"])],
        [
            "Suspicious Keywords",
            ", ".join(result["suspicious_keywords"])
            if result["suspicious_keywords"]
            else "None"
        ]
    ]

    indicator_table = Table(
        indicator_data,
        colWidths=[2.2 * inch, 4.1 * inch]
    )

    indicator_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkgrey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ])
    )

    story.append(indicator_table)

    # Explanations
    story.append(
        Paragraph("Why This URL Was Flagged", heading_style)
    )

    for explanation in explanations:

        story.append(
            Paragraph(
                "• " + explanation,
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 5))

    # Recommendation
    story.append(
        Paragraph("Security Recommendation", heading_style)
    )

    if level == "LOW":

        recommendation = (
            "The URL has a low risk score. "
            "Continue to verify the website before "
            "entering sensitive information."
        )

    elif level == "MEDIUM":

        recommendation = (
            "Proceed with caution. Verify the website "
            "through an independent source before "
            "providing personal information."
        )

    elif level == "HIGH":

        recommendation = (
            "Avoid entering passwords or sensitive "
            "information. Verify the destination before "
            "interacting with it."
        )

    else:

        recommendation = (
            "This URL contains several high-risk indicators. "
            "Avoid accessing it or entering sensitive information."
        )

    story.append(
        Paragraph(
            recommendation,
            styles["Normal"]
        )
    )

    document.build(story)

    return filename


def generate_email_report(email_text, score, level, result, explanations):

    os.makedirs("reports", exist_ok=True)

    filename = "reports/phishguard_email_report.pdf"

    document = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "EmailTitleStyle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=24,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        "EmailSubtitleStyle",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=11,
        spaceAfter=25
    )

    heading_style = ParagraphStyle(
        "EmailHeadingStyle",
        parent=styles["Heading2"],
        spaceBefore=15,
        spaceAfter=10
    )

    story = []

    # Title
    story.append(
        Paragraph("PHISHGUARD", title_style)
    )

    story.append(
        Paragraph(
            "Email Phishing Security Report",
            subtitle_style
        )
    )

    # Scan information
    story.append(
        Paragraph("Scan Information", heading_style)
    )

    scan_data = [
        ["Risk Score", f"{score}/100"],
        ["Risk Level", level],
        [
            "Scan Date",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ]
    ]

    scan_table = Table(
        scan_data,
        colWidths=[1.5 * inch, 4.8 * inch]
    )

    scan_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ])
    )

    story.append(scan_table)

    # Email content
    story.append(
        Paragraph("Analyzed Email", heading_style)
    )

    email_preview = email_text.replace(
        "\n",
        "<br/>"
    )

    story.append(
        Paragraph(
            email_preview,
            styles["Normal"]
        )
    )

    # Detected indicators
    story.append(
        Paragraph(
            "Detected Phishing Indicators",
            heading_style
        )
    )

    indicator_data = [
        ["Indicator", "Result"],
        [
            "Urgent Language",
            ", ".join(result["urgent_words"])
            if result["urgent_words"]
            else "None"
        ],
        [
            "Sensitive Information",
            ", ".join(result["sensitive_words"])
            if result["sensitive_words"]
            else "None"
        ],
        [
            "Suspicious Phrases",
            ", ".join(result["suspicious_words"])
            if result["suspicious_words"]
            else "None"
        ],
        [
            "Link Detected",
            "Yes" if result["has_link"] else "No"
        ]
    ]

    indicator_table = Table(
        indicator_data,
        colWidths=[2.2 * inch, 4.1 * inch]
    )

    indicator_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkgrey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ])
    )

    story.append(indicator_table)

    # Explanations
    story.append(
        Paragraph(
            "Why This Email Was Flagged",
            heading_style
        )
    )

    for explanation in explanations:

        story.append(
            Paragraph(
                "• " + explanation,
                styles["Normal"]
            )
        )

        story.append(
            Spacer(1, 5)
        )

    # Recommendation
    story.append(
        Paragraph(
            "Security Recommendation",
            heading_style
        )
    )

    if level == "LOW":

        recommendation = (
            "No major phishing indicators were detected. "
            "However, verify the sender before taking action."
        )

    elif level == "MEDIUM":

        recommendation = (
            "Be cautious before clicking links or providing "
            "personal information."
        )

    elif level == "HIGH":

        recommendation = (
            "Do not provide passwords, OTPs, banking details, "
            "or other sensitive information."
        )

    else:

        recommendation = (
            "Do not interact with this email until the sender "
            "has been independently verified."
        )

    story.append(
        Paragraph(
            recommendation,
            styles["Normal"]
        )
    )

    document.build(story)

    return filename