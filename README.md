# 🛡️ PhishGuard

### Phishing Detection & Security Analysis Platform

PhishGuard is a lightweight cybersecurity web application that analyzes
suspicious URLs and email messages for common phishing indicators.

The application uses a rule-based approach to identify potentially
suspicious characteristics and generates an explainable risk score and
risk level.

---

## 📌 Project Overview

Phishing attacks often use deceptive URLs and social-engineering messages
to trick users into clicking malicious links or sharing sensitive
information.

PhishGuard helps users identify common warning signs by analyzing URLs
and email content and presenting the detected indicators in an
easy-to-understand format.

The project was developed as a cybersecurity internship project.

---

## 🎯 Objectives

- Detect common phishing indicators in URLs.
- Analyze email messages for suspicious language.
- Generate an explainable security risk score.
- Classify results into LOW, MEDIUM, and HIGH risk levels.
- Provide security recommendations to users.
- Maintain a history of previous scans.
- Generate downloadable PDF security reports.
- Demonstrate basic secure web application development practices.

---

## ✨ Features

### 🔗 URL Security Analyzer

PhishGuard analyzes URLs for indicators such as:

- HTTPS usage
- IP address usage
- Long URLs
- `@` symbol
- Number of subdomains
- Suspicious keywords

The detected indicators are passed to the risk engine to calculate a
security risk score.

---

### 📧 Email Security Analyzer

The email analyzer checks messages for:

- Urgent or threatening language
- Requests for sensitive information
- Suspicious phishing phrases
- Links

The detected indicators are used to calculate an email risk score.

---

### 📊 Risk Scoring

PhishGuard uses a rule-based weighted scoring system.

The result contains:

- Risk Score
- Risk Level
- Detected Indicators
- Explanation of detected risks
- Recommended Security Action

Risk levels:

| Score Range | Risk Level |
|-------------|------------|
| 0–30 | LOW |
| 31–60 | MEDIUM |
| 61–100 | HIGH |

---

### 📝 Explainable Results

Instead of only saying that a URL or email is suspicious, PhishGuard
explains why it was flagged.

For example:

- URL uses an IP address.
- HTTPS is not used.
- Suspicious keyword detected.
- Email contains urgent language.
- Email requests sensitive information.

This makes the analysis easier for users to understand.

---

### 💾 Scan History

PhishGuard stores scan results locally using SQLite.

Users can view previous:

- URL scans
- Email scans
- Risk scores
- Risk levels
- Scan dates

---

### 📈 Dashboard

The dashboard provides an overview of stored scans and risk categories.

It helps visualize the security analysis performed by the application.

---

### 📄 PDF Security Reports

Users can generate PDF reports for:

- URL analysis
- Email analysis

The reports contain the scan information, risk score, detected
indicators, explanations, and security recommendations.

---

### 🔐 Security Features

The application includes several basic security practices:

- URL input validation
- Email input validation
- Custom 404 error handling
- Custom 500 error handling
- Security response headers
- Disabled Flask debug mode in the final configuration
- Separation of analysis and application logic

---

## 🏗️ System Architecture

```text
                    User
                      │
                      ▼
              Flask Web Interface
                      │
          ┌───────────┴───────────┐
          │                       │
          ▼                       ▼
     URL Analyzer           Email Analyzer
          │                       │
          ▼                       ▼
     URL Risk Engine       Email Risk Engine
          │                       │
          └───────────┬───────────┘
                      │
                      ▼
              Explainable Result
                      │
             ┌────────┴────────┐
             │                 │
             ▼                 ▼
        SQLite Database     PDF Report
             │
             ▼
       History / Dashboard