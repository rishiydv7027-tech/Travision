# backend/routes/data_api.py

from fastapi import APIRouter, UploadFile, File
import os
import pandas as pd

# ✅ Create router
router = APIRouter(tags=["Data API"])

# ✅ Upload endpoint
@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        # Create directories if they don’t exist
        raw_dir = os.path.join("data", "raw")
        os.makedirs(raw_dir, exist_ok=True)

        # Save uploaded file
        file_path = os.path.join(raw_dir, file.filename)
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        # Optional: Read file with pandas to confirm it’s valid
        df = pd.read_csv(file_path)

        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "rows": len(df),
            "columns": list(df.columns)
        }

    except Exception as e:
        return {"error": str(e)}

# ✅ Endpoint to list uploaded files
@router.get("/list")
def list_files():
    raw_dir = os.path.join("data", "raw")
    if not os.path.exists(raw_dir):
        return {"files": []}
    
    files = os.listdir(raw_dir)
    return {"files": files}

# ✅ Endpoint to delete all uploaded files (optional cleanup)
@router.delete("/clear")
def clear_data():
    raw_dir = os.path.join("data", "raw")
    if os.path.exists(raw_dir):
        for f in os.listdir(raw_dir):
            os.remove(os.path.join(raw_dir, f))
        return {"message": "All raw files deleted successfully"}
    return {"message": "No files found"}
