from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load the trained model
model = joblib.load("football_model.pkl")

# Initialize FastAPI
app = FastAPI()

# Define input data model
class FootballInput(BaseModel):
    feature1: float
    feature2: float
    feature3: float  # add as many features as your model requires

# Define prediction endpoint
@app.post("/predict_football")
def predict_football(data: FootballInput):
    features = np.array([[data.feature1, data.feature2, data.feature3]])
    prediction = model.predict(features)[0]
    return {"prediction": str(prediction)}

# Optional root endpoint
@app.get("/")
def read_root():
    return {"message": "Football prediction API is running."}
