from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from server.app.services.camera_stream import CameraStreamService

router = APIRouter()
camera_service = CameraStreamService()

class CaptureRequest(BaseModel):
    filename: str
    format: Optional[str] = "jpg"

@router.post("/camera/start")
async def start_camera():
    try:
        camera_service.start_stream()
        return {"message": "Camera stream started"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/camera/stop")
async def stop_camera():
    try:
        camera_service.stop_stream()
        return {"message": "Camera stream stopped"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/camera/capture")
async def capture_image(request: CaptureRequest):
    try:
        camera_service.capture_image(request.filename, request.format)
        return {"message": f"Image captured and saved as {request.filename}.{request.format}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/camera/status")
async def get_camera_status():
    try:
        status = camera_service.get_status()
        return {"status": status}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))