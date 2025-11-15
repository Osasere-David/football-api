from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

# Load model
model = joblib.load("football_model.pkl")

# Request schema
class MatchData(BaseModel):
    home_strength: float
    away_strength: float
    home_form: float
    away_form: float

@app.get("/")
def home():
    return {"status": "Football prediction API running"}

@app.post("/predict")
def predict(data: MatchData):
    x = np.array([[data.home_strength, data.away_strength, data.home_form, data.away_form]])
    prob = model.predict_proba(x)[0][1]
    pred = model.predict(x)[0]

    return {
        "prediction": "Home Win" if pred == 1 else "Away Win",
        "confidence": float(prob)
    }
