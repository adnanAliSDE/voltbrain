# app/main.py
from fastapi import FastAPI
from .inference.predictor import predict

app = FastAPI()


@app.get("/")
def home():
    return {"message": "VoltBrain API"}


@app.post("/predict")
def classify(features: list):
    return predict(features)
