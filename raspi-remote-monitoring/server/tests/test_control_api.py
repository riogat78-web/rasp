import pytest
from fastapi.testclient import TestClient
from server.app.main import app

client = TestClient(app)

def test_control_api_start_camera():
    response = client.post("/api/control/start_camera")
    assert response.status_code == 200
    assert response.json() == {"message": "Camera started successfully"}

def test_control_api_stop_camera():
    response = client.post("/api/control/stop_camera")
    assert response.status_code == 200
    assert response.json() == {"message": "Camera stopped successfully"}

def test_control_api_capture_photo():
    response = client.post("/api/control/capture_photo")
    assert response.status_code == 200
    assert response.json() == {"message": "Photo captured successfully"}

def test_control_api_set_camera_settings():
    settings = {"resolution": "1920x1080", "framerate": 30}
    response = client.post("/api/control/set_camera_settings", json=settings)
    assert response.status_code == 200
    assert response.json() == {"message": "Camera settings updated successfully"}

def test_control_api_invalid_command():
    response = client.post("/api/control/invalid_command")
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid command"}