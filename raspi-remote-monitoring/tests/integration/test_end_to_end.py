from fastapi.testclient import TestClient
from server.app.main import app

client = TestClient(app)

def test_end_to_end_camera_control():
    # Step 1: Start the camera stream
    response = client.post("/api/camera/start")
    assert response.status_code == 200
    assert response.json() == {"message": "Camera stream started"}

    # Step 2: Capture a photo
    response = client.post("/api/camera/capture")
    assert response.status_code == 200
    assert "photo_url" in response.json()

    # Step 3: Stop the camera stream
    response = client.post("/api/camera/stop")
    assert response.status_code == 200
    assert response.json() == {"message": "Camera stream stopped"}

def test_end_to_end_audio_control():
    # Step 1: Start audio capture
    response = client.post("/api/audio/start")
    assert response.status_code == 200
    assert response.json() == {"message": "Audio capture started"}

    # Step 2: Stop audio capture
    response = client.post("/api/audio/stop")
    assert response.status_code == 200
    assert response.json() == {"message": "Audio capture stopped"}

def test_end_to_end_live_stream():
    # Step 1: Start live stream
    response = client.post("/api/control/start_live_stream")
    assert response.status_code == 200
    assert response.json() == {"message": "Live stream started"}

    # Step 2: Check live stream status
    response = client.get("/api/control/live_stream_status")
    assert response.status_code == 200
    assert response.json() == {"status": "streaming"}

    # Step 3: Stop live stream
    response = client.post("/api/control/stop_live_stream")
    assert response.status_code == 200
    assert response.json() == {"message": "Live stream stopped"}