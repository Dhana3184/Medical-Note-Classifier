import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

# Sample data (replace with dataset)
data = {
    "text": [
        "patient has fever and cough",
        "persistent headache and fatigue",
        "shortness of breath and chest pain",
        "nausea and dizziness reported",
        "diabetes diagnosis confirmed",
        "hypertension and high blood pressure",
        "acute respiratory infection diagnosed",
        "migraine condition identified",
        "prescribed antibiotics treatment",
        "started chemotherapy sessions",
        "physical therapy for recovery",
        "insulin injections administered"
    ],
    "label": [
        "Respiratory", "Neurological", "Respiratory", "Neurological",
        "Endocrine", "Cardiovascular", "Respiratory", "Neurological",
        "General", "Oncology", "Orthopedic", "Endocrine"
    ]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['text'])

model = LogisticRegression()
model.fit(X, df['label'])

# Save
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model trained and saved")