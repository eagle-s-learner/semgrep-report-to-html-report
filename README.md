# Vulnerable Spring Boot Application
# 📄 Semgrep Report to HTML Report

A **Python-based tool** to convert Semgrep JSON security scan reports into beautiful, readable **HTML reports** with enhanced visualization and filtering capabilities.

---

## 📋 Overview

This tool takes the JSON output from Semgrep security scans and transforms it into an **interactive HTML report** that makes it easier to:

- Review security issues
- Analyze vulnerability trends
- Share findings with your team

---

## ✨ Features

✅ **Beautiful HTML Output**  
Clean, professional-looking reports

📊 **Visual Dashboard**  
Easy-to-read summary of findings

🔍 **Filtering & Search**  
Quickly find specific vulnerabilities

📈 **Severity Categorization**  
Organized by severity levels (Info, Low, Medium, High, Critical)

💡 **Detailed Information**  
Full context for each finding, including rule, message, and impacted file/line

🔗 **Source Code Links**  
Direct links to vulnerable code locations (when available)

📱 **Responsive Design**  
Looks great on both desktop and mobile devices

---

## 🚀 Quick Start

### ✅ Prerequisites

- Python `3.7` or higher
- Java 17 or higher

---

### 📦 Installation & Project setup

Install dependencies in a virtual environment:

```bash
git clone https://github.com/eagle-s-learner/semgrep-report-to-html-report.git
cd semgrep-report-to-html-report
```
## 🛠️ Local Setup (Semgrep Inside Virtual Environment)

This guide shows you how to install Semgrep **inside the project only** (not globally), scan a vulnerable Spring Boot application, and generate a detailed HTML report.

---

### ✅ 1. Create and Activate Python Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

You should see `(.venv)` prefix in your terminal — that confirms the environment is active.

---

### 📦 2. Install Semgrep Inside the Virtual Environment

Now install Semgrep locally into the project (inside `.venv`):

```bash
pip install semgrep
```

✅ This installs Semgrep only within `.venv/` — nothing is installed globally.

---

### 🧪 3. Run Semgrep on a Target Project

Let’s say your vulnerable Spring Boot project is located at:

```
../vulnerable-spring-boot-app
```

With the virtual environment activated, run:

```powershell
.venv\Scripts\Activate.ps1

# Run Semgrep scan
semgrep scan --config "p/owasp-top-ten" ../vulnerable-spring-boot-app --json --output semgrep-report.json
```

🔍 This will:

- Use the OWASP Top 10 rules
- Scan the folder `../vulnerable-spring-boot-app`
- Save results as `semgrep-report.json` in the current folder

---

### 📝 4. Generate the HTML Report

Still inside the `semgrep-report-to-html-report` folder, run:

```bash
python generate_report.py
```

✅ This generates an HTML file like:

```
semgrep_report.html
```

You can now open the report in your browser for a visual summary of the vulnerabilities.

---

