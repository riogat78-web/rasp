from fastapi import FastAPI

app = FastAPI()

from .api import camera, audio, control

app.include_router(camera.router, prefix="/camera", tags=["camera"])
app.include_router(audio.router, prefix="/audio", tags=["audio"])
app.include_router(control.router, prefix="/control", tags=["control"])