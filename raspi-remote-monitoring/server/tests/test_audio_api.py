import unittest
from server.app.api.audio import AudioAPI
from fastapi.testclient import TestClient

class TestAudioAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(AudioAPI)

    def test_start_audio_stream(self):
        response = self.client.post("/audio/start")
        self.assertEqual(response.status_code, 200)
        self.assertIn("streaming", response.json())

    def test_stop_audio_stream(self):
        response = self.client.post("/audio/stop")
        self.assertEqual(response.status_code, 200)
        self.assertIn("stopped", response.json())

    def test_audio_playback(self):
        response = self.client.post("/audio/play", json={"file": "test.mp3"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("playing", response.json())

    def test_audio_capture(self):
        response = self.client.post("/audio/capture")
        self.assertEqual(response.status_code, 200)
        self.assertIn("captured", response.json())

if __name__ == "__main__":
    unittest.main()