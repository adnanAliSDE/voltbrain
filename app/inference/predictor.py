# app/inference/predictor.py
import joblib

svm = joblib.load("../models/model_v1.pkl")

scaler = joblib.load("../models/scaler.pkl")

THRESHOLD = 0.8


def predict(features):
    X = scaler.transform([features])
    probs = svm.predict_proba(X)[0]
    idx = probs.argmax()
    pred = svm.classes_[idx]
    conf = probs[idx]

    if conf < THRESHOLD:
        pred = "Misc"
    return {"appliance": pred, "confidence": float(conf)}
