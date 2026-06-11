def analyze_resume(text):
    feedback = []
    if "Python" not in text:
        feedback.append("Add Python skills to your resume.")
    if "team" not in text.lower():
        feedback.append("Mention teamwork or collaboration experience.")
    if "project" not in text.lower():
        feedback.append("Add project experience to strengthen your resume.")
    if not feedback:
        feedback.append("Great job! Your resume has key elements.")
    return feedback
