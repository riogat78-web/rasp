from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from server.app.services.command_queue import CommandQueue

router = APIRouter()
command_queue = CommandQueue()

class ControlCommand(BaseModel):
    command: str
    parameters: Optional[dict] = None

@router.post("/control")
async def control_device(command: ControlCommand):
    try:
        # Add the command to the command queue
        command_queue.add_command(command.command, command.parameters)
        return {"status": "success", "message": "Command added to queue."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/control/status")
async def get_command_status():
    try:
        status = command_queue.get_status()
        return {"status": "success", "data": status}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))