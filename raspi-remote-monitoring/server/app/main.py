from fastapi import FastAPI, WebSocket, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from server.app.api import camera, audio, control
from server.app.config import settings
from server.app.dependencies import get_db
from server.app.repositories.session_store import SessionStore

app = FastAPI()

# Middleware for CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files
app.mount("/static", StaticFiles(directory="server/static"), name="static")

# Include API routers
app.include_router(camera.router, prefix="/api/camera", tags=["camera"])
app.include_router(audio.router, prefix="/api/audio", tags=["audio"])
app.include_router(control.router, prefix="/api/control", tags=["control"])

# WebSocket endpoint for live video stream
@app.websocket("/ws/video")
async def video_stream(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        # Handle incoming data from the client
        # Here you would typically send commands to the Raspberry Pi
        await websocket.send_text(f"Message text was: {data}")

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Main entry point
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.HOST, port=settings.PORT)