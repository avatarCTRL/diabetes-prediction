
import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel, Field

saved = joblib.load("model.joblib")

app = FastAPI()


class Patient(BaseModel):
    pregnancies: int = Field(ge=0, le=17)
    glucose: int = Field(ge=0, le=199)
    blood_pressure: int = Field(ge=0, le=122)
    skin_thickness: int = Field(ge=0, le=99)
    insulin: int = Field(ge=0, le=846)
    bmi: float = Field(ge=0, le=64.1)
    diabetes_pedigree: float = Field(gt=0.078, le=2.42)
    age: int = Field(gt=0, le=100)


@app.get("/")
def test():
    return {"message": "Diabetes Prediction API is working"}


@app.post("/predict")
def predict(patient: Patient):

    data = pd.DataFrame([{
        "Pregnancies": patient.pregnancies,
        "Glucose": patient.glucose,
        "Blood pressure": patient.blood_pressure,
        "Skin thickness": patient.skin_thickness,
        "Insulin": patient.insulin,
        "Body mass index": patient.bmi,
        "Diabetes pedigree function": patient.diabetes_pedigree,
        "Age": patient.age
    }])

    prediction = int(saved.predict(data)[0])

    probability = float(saved.predict_proba(data)[0][1]) * 100

    outcome = (
        "Diabetes Detected"
        if prediction == 1
        else "No Diabetes Detected"
    )

    return {
        "outcome": outcome,
        "prediction": prediction,
        "probability": round(probability, 2)
    }