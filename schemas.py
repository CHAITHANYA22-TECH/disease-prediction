from pydantic import BaseModel

class PredictRequest(BaseModel):
    district: str
    week: int
    rainfall: float
    temperature: float
    population: int
