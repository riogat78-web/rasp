from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from pydantic import BaseModel
from typing import List

router = APIRouter()

class AudioCommand(BaseModel):
    action: str
    volume: int = None

active_connections: List[WebSocket] = []

@router.websocket("/ws/audio")
async def audio_websocket(websocket: WebSocket):
    await websocket.accept()
    active_connections.append(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            command = AudioCommand.parse_raw(data)
            await handle_audio_command(command)
    except WebSocketDisconnect:
        active_connections.remove(websocket)

async def handle_audio_command(command: AudioCommand):
    if command.action == "play":
        await play_audio(command.volume)
    elif command.action == "stop":
        await stop_audio()

async def play_audio(volume: int):
    # Logic to play audio at the specified volume
    for connection in active_connections:
        await connection.send_text(f"Playing audio at volume: {volume}")

async def stop_audio():
    # Logic to stop audio playback
    for connection in active_connections:
        await connection.send_text("Audio playback stopped")