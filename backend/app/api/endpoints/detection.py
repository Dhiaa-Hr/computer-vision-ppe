import shutil
import uuid
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core import config
from app.services.yolo_service import YOLOService

router = APIRouter()

@router.get("/health")
async def health_check():
    from app.core.model_loader import ModelLoader
    model = ModelLoader.get_model()
    return {
        "status": "healthy" if model else "unhealthy",
        "classes": list(model.names.values()) if model else []
    }

@router.post("/image")
async def detect_image(file: UploadFile = File(...)):
    temp_path = config.UPLOAD_DIR / f"{uuid.uuid4()}_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        return YOLOService.process_image(temp_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/video")
async def detect_video(file: UploadFile = File(...)):
    temp_path = config.UPLOAD_DIR / f"{uuid.uuid4()}_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        return YOLOService.process_video(temp_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
