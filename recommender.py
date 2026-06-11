def recommend_careers(text):
    careers = []
    if "data" in text.lower():
        careers.append("Data Scientist")
    if "web" in text.lower():
        careers.append("Full Stack Developer")
    if "analysis" in text.lower():
        careers.append("Business Analyst")
    if not careers:
        careers.append("General Software Engineer")
    return careers
