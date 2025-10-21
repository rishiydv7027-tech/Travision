# backend/app.py

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import pandas as pd

# ✅ Create FastAPI app
app = FastAPI(title="TraVision Backend (dev)")

# ✅ Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change later to your Netlify/React domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Import routers if any (optional)
from backend.routes import data_api, model_api
app.include_router(data_api.router, prefix="/data")
app.include_router(model_api.router, prefix="/model")

# ✅ Health check route
@app.get("/health")
def health():
    return {"status": "ok"}

# ✅ Example endpoint for testing
@app.get("/predict-summary")
def predict_summary():
    return {
        "total_predictions": 120,
        "accuracy": 94.5,
        "top_class": "Safe",
        "chart_data": [
            {"name": "Safe", "value": 80},
            {"name": "Risky", "value": 25},
            {"name": "Danger", "value": 15},
        ],
    }

# ✅ CSV Upload Endpoint
@app.post("/upload-data")
async def upload_data(file: UploadFile = File(...)):
    try:
        raw_folder = os.path.join("data", "raw")
        os.makedirs(raw_folder, exist_ok=True)

        file_path = os.path.join(raw_folder, file.filename)
        contents = await file.read()

        with open(file_path, "wb") as f:
            f.write(contents)

        return {"status": "success", "filename": file.filename}

    except Exception as e:
        return {"status": "error", "detail": str(e)}

# ✅ Data processing route
@app.get("/process-data")
def process_data():
    try:
        raw_path = os.path.join("data", "raw", "travel_test.csv")

        if not os.path.exists(raw_path):
            return {"error": "CSV file not found. Please upload it first."}

        df = pd.read_csv(raw_path)

        processed_folder = os.path.join("data", "processed")
        os.makedirs(processed_folder, exist_ok=True)

        processed_path = os.path.join(processed_folder, "processed_travel.csv")
        df.to_csv(processed_path, index=False)

        return {"message": "Data processed successfully", "saved_to": processed_path}

    except Exception as e:
        return {"error": str(e)}

# ✅ Entry point
if __name__ == "__main__":
    uvicorn.run("backend.app:app", host="127.0.0.1", port=8000, reload=True)
