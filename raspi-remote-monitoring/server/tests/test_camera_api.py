import pytest
from fastapi.testclient import TestClient
from server.app.main import app

client = TestClient(app)

def test_start_camera_stream():
    response = client.post("/api/camera/start")
    assert response.status_code == 200
    assert response.json() == {"message": "Camera stream started"}

def test_stop_camera_stream():
    response = client.post("/api/camera/stop")
    assert response.status_code == 200
    assert response.json() == {"message": "Camera stream stopped"}

def test_capture_image():
    response = client.post("/api/camera/capture")
    assert response.status_code == 200
    assert "image_url" in response.json()

def test_get_camera_status():
    response = client.get("/api/camera/status")
    assert response.status_code == 200
    assert "is_streaming" in response.json()