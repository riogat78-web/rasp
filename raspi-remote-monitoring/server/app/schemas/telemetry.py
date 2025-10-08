from pydantic import BaseModel
from typing import Optional

class TelemetryData(BaseModel):
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    battery_level: Optional[int] = None
    timestamp: str

class TelemetryResponse(BaseModel):
    success: bool
    data: TelemetryData
    message: Optional[str] = None