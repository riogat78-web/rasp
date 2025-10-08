from pydantic import BaseModel
from typing import Optional

class ControlCommand(BaseModel):
    command: str
    parameters: Optional[dict] = None

class ControlResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None

class CameraSettings(BaseModel):
    resolution: str
    framerate: int
    brightness: Optional[int] = None
    contrast: Optional[int] = None
    saturation: Optional[int] = None

class AudioSettings(BaseModel):
    volume: int
    mute: bool

class CommandStatus(BaseModel):
    command_id: str
    status: str
    timestamp: str