from fastapi import APIRouter
from app.models.schemas import PredictRequest
import random

router = APIRouter(prefix="/predict", tags=["Prediction"])

@router.post("/")
def predict_disease(data: PredictRequest):
    risk_score = random.uniform(0, 1)

    return {
        "district": data.district,
        "risk_score": round(risk_score, 2),
        "risk_level": "HIGH" if risk_score > 0.7 else "LOW"
    }
