# backend/routes/model_api.py

from fastapi import APIRouter
from pydantic import BaseModel
import pandas as pd
import os

# ✅ Create router
router = APIRouter(tags=["Model API"])

# ✅ Define input data schema
class TripData(BaseModel):
    distance: float
    time: float
    mode: str

# ✅ Mock prediction logic
def mock_predict(distance, time, mode):
    """Temporary fake ML prediction for demo purposes."""
    if distance < 3:
        return "Walk"
    elif distance < 10:
        return "Bike"
    elif distance < 20:
        return "Car"
    else:
        return "Bus"

# ✅ POST route for prediction
@router.post("/predict")
def predict_trip(data: TripData):
    try:
        prediction = mock_predict(data.distance, data.time, data.mode)
        result = {
            "input": data.dict(),
            "predicted_mode": prediction,
            "confidence": 0.85  # placeholder
        }
        return result
    except Exception as e:
        return {"error": str(e)}

# ✅ Endpoint to test model availability
@router.get("/status")
def model_status():
    model_path = os.path.join("models", "travel_model.pkl")
    exists = os.path.exists(model_path)
    return {
        "model_found": exists,
        "message": "Model loaded successfully" if exists else "No trained model yet (using mock predictions)"
    }

# ✅ Optional: test route for bulk prediction
@router.post("/bulk-predict")
def bulk_predict(data: list[TripData]):
    try:
        df = pd.DataFrame([d.dict() for d in data])
        df["predicted_mode"] = df.apply(
            lambda x: mock_predict(x.distance, x.time, x.mode), axis=1
        )
        return df.to_dict(orient="records")
    except Exception as e:
        return {"error": str(e)}
