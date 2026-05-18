from flask import Flask, request, jsonify
from flask_cors import CORS
from pypdf import PdfReader
import re

app = Flask(__name__)
CORS(app)


def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""

    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content + "\n"

    return text


def analyze_resume_text(text):
    text_lower = text.lower()

    keywords = [
        "python", "sql", "react", "javascript", "flask", "api",
        "machine learning", "data", "git", "docker", "html", "css",
        "database", "frontend", "backend", "project", "agile",
        "object oriented", "oop", "pandas", "numpy"
    ]

    found = []
    missing = []

    for keyword in keywords:
        if keyword in text_lower:
            found.append(keyword)
        else:
            missing.append(keyword)

    score = min(100, int((len(found) / len(keywords)) * 100) + 20)

    strengths = []
    if "python" in found:
        strengths.append("Strong Python foundation")
    if "sql" in found:
        strengths.append("Database and SQL exposure")
    if "react" in found or "javascript" in found:
        strengths.append("Frontend development experience")
    if "machine learning" in found:
        strengths.append("AI/ML project relevance")
    if "project" in found:
        strengths.append("Project-based practical experience")

    if not strengths:
        strengths.append("Resume has basic structure but needs stronger technical keywords")

    result = f"""
ATS SCORE: {score}/100

KEY STRENGTHS:
- """ + "\n- ".join(strengths) + f"""

MATCHED KEYWORDS:
- {", ".join(found) if found else "No major technical keywords found"}

MISSING SKILLS / KEYWORDS:
- {", ".join(missing[:10])}

IMPROVEMENT SUGGESTIONS:
- Add more role-specific keywords from the job description.
- Add measurable project impact like accuracy, response time, automation, or dashboard usage.
- Mention Python, SQL, React, REST APIs, Flask, and Git clearly in your skills section.
- Add 2-3 strong project bullet points with tools and outcomes.
- Keep the resume single page and ATS-friendly.

SUITABLE ROLES:
- Software Engineer
- Python Developer
- Full Stack Developer
- AI/ML Engineer Intern
- Data Analyst / Data Engineer Entry-Level
"""

    return result


@app.route("/")
def home():
    return jsonify({"message": "AI Resume Analyzer Backend Running"})


@app.route("/analyze", methods=["POST"])
def analyze_resume():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    resume_text = extract_text(file)

    if not resume_text.strip():
        return jsonify({"error": "Could not read text from PDF"}), 400

    analysis = analyze_resume_text(resume_text)

    return jsonify({"analysis": analysis})


if __name__ == "__main__":
    app.run(debug=True)