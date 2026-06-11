from flask import Flask, render_template, request
from resume_utils import analyze_resume
from recommender import recommend_careers
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    if "resume" not in request.files:
        return "No file uploaded", 400
    file = request.files["resume"]
    if file.filename == "":
        return "Empty file name", 400

    resume_text = file.read().decode("utf-8", errors="ignore")
    resume_feedback = analyze_resume(resume_text)
    career_suggestions = recommend_careers(resume_text)

    return render_template("result.html", feedback=resume_feedback, careers=career_suggestions)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(debug=True, host="0.0.0.0", port=port)
