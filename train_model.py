import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

# Expanded realistic dataset
data = {
    "resume": [
        "python machine learning deep learning sql data analysis ai cloud projects",
        "teamwork leadership communication adaptability problem solving",
        "java backend development sql database management",
        "excellent communication and leadership skills with project management",
        "data science artificial intelligence neural networks research",
        "strong teamwork and interpersonal skills",
        "cloud computing aws docker kubernetes devops",
        "good verbal communication and presentation skills",
        "full stack web development react node js mongodb",
        "critical thinking leadership strategic planning"
    ],
    "label": [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer(stop_words="english", max_features=500)
X = vectorizer.fit_transform(df["resume"])
y = df["label"]

model = LogisticRegression()
model.fit(X, y)

pickle.dump(model, open("resume_model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model trained successfully!")
