from fastapi import APIRouter

router = APIRouter()

from . import camera, audio, control

router.include_router(camera.router, prefix="/camera", tags=["camera"])
router.include_router(audio.router, prefix="/audio", tags=["audio"])
router.include_router(control.router, prefix="/control", tags=["control"])