import pickle
import re

vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
model = pickle.load(open("resume_model.pkl", "rb"))

technical_keywords = [
    "python","java","machine learning","deep learning","sql",
    "data","ai","cloud","aws","docker","kubernetes",
    "react","node","database","devops"
]

soft_keywords = [
    "leadership","communication","teamwork",
    "problem solving","adaptability",
    "management","critical thinking","presentation"
]

def analyze_resume(text):

    if not text.strip():
        return 0, 0, 0, "Please enter resume text."

    text_clean = re.sub(r'[^a-zA-Z ]', '', text.lower())

    X = vectorizer.transform([text_clean])
    prediction_prob = model.predict_proba(X)[0][1]

    tech_score = sum(word in text.lower() for word in technical_keywords) * 6
    soft_score = sum(word in text.lower() for word in soft_keywords) * 6

    ai_score = int(prediction_prob * 40)

    overall_score = min(tech_score + soft_score + ai_score, 100)

    feedback = generate_feedback(overall_score)

    return tech_score, soft_score, overall_score, feedback


def generate_feedback(score):

    if score < 40:
        return "Your resume needs improvement. Add more technical skills and measurable achievements."
    elif score < 70:
        return "Your resume is decent. Try adding quantified results and more advanced technical keywords."
    else:
        return "Excellent resume strength! Focus on showcasing impact and leadership."
