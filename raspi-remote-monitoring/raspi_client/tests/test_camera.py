import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np

from raspi_client.app.camera.camera_controller import CameraController


class TestCameraController(unittest.TestCase):
    def setUp(self) -> None:
        self.video_capture_patch = patch(
            "raspi_client.app.camera.camera_controller.cv2.VideoCapture"
        )
        self.mock_video_capture = self.video_capture_patch.start()

        fake_capture = MagicMock()
        fake_capture.isOpened.return_value = True
        fake_capture.open.return_value = True
        fake_capture.read.return_value = (True, np.zeros((480, 640, 3), dtype=np.uint8))
        self.mock_video_capture.return_value = fake_capture

        # Force OpenCV backend by ensuring no Picamera2 is detected
        self.picamera_patch = patch(
            "raspi_client.app.camera.camera_controller.Picamera2", new=None
        )
        self.picamera_patch.start()

        self.controller = CameraController(stream_host="127.0.0.1", stream_port=9999)
        self.controller._cv_capture = fake_capture

    def tearDown(self) -> None:
        self.video_capture_patch.stop()
        self.picamera_patch.stop()

    def test_start_stream_spawns_thread(self) -> None:
        def fake_loop(self_obj):
            self_obj._is_streaming = False

        with patch.object(
            CameraController, "_stream_loop", autospec=True, side_effect=fake_loop
        ) as mock_loop:
            self.controller.start_stream()
            self.assertTrue(mock_loop.called)

    def test_capture_photo_creates_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            self.controller.capture_dir = Path(tmpdir)
            photo_path = self.controller.capture_photo("test.jpg")
            self.assertTrue(photo_path.exists())

    def test_handle_command_capture(self) -> None:
        with patch.object(self.controller, "capture_photo", return_value=Path("/tmp/f.jpg")) as mock_capture:
            self.controller.handle_command({"action": "capture"})
            mock_capture.assert_called_once()


if __name__ == "__main__":  # pragma: no cover
    unittest.main()