import pickle
import os

def load_resources():
    model_path = "model.pkl"
    vectorizer_path = "vectorizer.pkl"
    
    if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
        return None, None
    
    model = pickle.load(open(model_path, "rb"))
    vectorizer = pickle.load(open(vectorizer_path, "rb"))
    return model, vectorizer

def predict_medical_text(text):
    model, vectorizer = load_resources()
    if model is None or vectorizer is None:
        return {"error": "Model or Vectorizer not found. Please run train.py first."}
    
    # Simple symptom keyword extraction
    medical_keywords = [
        "fever", "cough", "headache", "fatigue", "nausea", 
        "dizziness", "pain", "shortness of breath", "chest pain",
        "diabetes", "hypertension", "infection", "migraine"
    ]
    detected_symptoms = [kw for kw in medical_keywords if kw in text.lower()]
    
    X = vectorizer.transform([text])
    
    # Get prediction and confidence
    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]
    class_idx = list(model.classes_).index(prediction)
    confidence = probabilities[class_idx]
    
    return {
        "condition": prediction,
        "confidence": confidence,
        "symptoms": detected_symptoms if detected_symptoms else ["None detected"]
    }
