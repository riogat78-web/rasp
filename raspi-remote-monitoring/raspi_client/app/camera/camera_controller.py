import json
import logging
import socket
import struct
import threading
import time
from datetime import datetime
from pathlib import Path
from typing import Optional, Tuple

import cv2

from ..config import Config

try:
    from picamera2 import Picamera2  # type: ignore[import]
    from libcamera import Transform  # type: ignore[import]
except (ImportError, ModuleNotFoundError):
    Picamera2 = None  # type: ignore
    MappedArray = None  # type: ignore
    Transform = None  # type: ignore


LOGGER = logging.getLogger(__name__)


class CameraUnavailableError(RuntimeError):
    """Raised when no camera backend is available."""


def _parse_resolution(value: str) -> Tuple[int, int]:
    try:
        width_str, height_str = value.lower().split("x")
        return int(width_str), int(height_str)
    except Exception as exc:  # pragma: no cover - defensive programming
        raise ValueError(f"Invalid resolution format: {value}") from exc


class CameraController:
    """Camera controller compatible with libcamera / Picamera2 on modern Raspberry Pi OS."""

    def __init__(
        self,
        stream_host: Optional[str] = None,
        stream_port: Optional[int] = None,
    ) -> None:
        self.resolution = _parse_resolution(Config.CAMERA_RESOLUTION)
        self.target_fps = Config.CAMERA_FPS
        self.stream_host = stream_host or Config.CAMERA_STREAM_HOST
        self.stream_port = stream_port or Config.CAMERA_STREAM_PORT
        self.capture_dir = Path(Config.CAMERA_CAPTURE_DIR).expanduser()
        self.capture_dir.mkdir(parents=True, exist_ok=True)

        self._stream_socket: Optional[socket.socket] = None
        self._stream_thread: Optional[threading.Thread] = None
        self._stream_lock = threading.Lock()
        self._is_streaming = False
        self._backend = "opencv"
        self._camera_running = False

        self._init_camera_backend()

    def _init_camera_backend(self) -> None:
        if Picamera2 is not None:
            LOGGER.info("Initializing Picamera2 backend for libcamera")
            self._backend = "picamera2"
            self._picamera = Picamera2()
            transform = Transform(vflip=0, hflip=0) if Transform else None
            self._video_config = self._picamera.create_video_configuration(
                main={"size": self.resolution, "format": "RGB888"},
                controls={"FrameDurationLimits": (int(1e6 / self.target_fps), int(1e6 / max(self.target_fps, 1)))}
                if self.target_fps
                else None,
                transform=transform,
            )
            self._still_config = self._picamera.create_still_configuration(
                main={"size": self.resolution, "format": "JPEG"},
                transform=transform,
            )
            self._picamera.configure(self._video_config)
        else:
            LOGGER.warning(
                "Picamera2 not available; falling back to OpenCV VideoCapture."
            )
            self._backend = "opencv"
            self._cv_capture = cv2.VideoCapture(0)
            if not self._cv_capture.isOpened():
                raise CameraUnavailableError(
                    "No camera backend available. Install python3-picamera2 on Raspberry Pi or connect a USB camera."
                )

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------
    def start_stream(self) -> None:
        if self._is_streaming:
            LOGGER.debug("Camera stream already running")
            return

        if not self.stream_host:
            raise ValueError(
                "Stream host is not configured. Set CAMERA_STREAM_HOST env variable or pass stream_host argument."
            )

        LOGGER.info("Starting camera stream to %s:%s", self.stream_host, self.stream_port)
        self._is_streaming = True
        self._stream_thread = threading.Thread(target=self._stream_loop, name="camera-stream", daemon=True)
        self._stream_thread.start()

    def stop_stream(self) -> None:
        if not self._is_streaming:
            return
        LOGGER.info("Stopping camera stream")
        self._is_streaming = False
        if self._stream_thread:
            self._stream_thread.join(timeout=5)
            self._stream_thread = None
        with self._stream_lock:
            if self._stream_socket:
                try:
                    self._stream_socket.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass
                self._stream_socket.close()
                self._stream_socket = None

    def capture_photo(self, filename: Optional[str] = None) -> Path:
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        target = Path(filename) if filename else Path(f"capture_{timestamp}.jpg")
        if not target.is_absolute():
            target = self.capture_dir / target
        target.parent.mkdir(parents=True, exist_ok=True)

        LOGGER.info("Capturing still image to %s", target)

        if self._backend == "picamera2":
            self._ensure_running_for_still()
            self._picamera.switch_mode_and_capture_file(self._still_config, str(target))
            self._ensure_video_mode()
        else:
            self._ensure_cv_capture()
            success, frame = self._cv_capture.read()
            if not success:
                raise RuntimeError("Failed to read frame from OpenCV backend")
            cv2.imwrite(str(target), frame)
        return target

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------
    def _ensure_video_mode(self) -> None:
        if self._backend != "picamera2":
            return
        if not self._camera_running:
            self._picamera.configure(self._video_config)
            self._picamera.start()
            self._camera_running = True

    def _ensure_running_for_still(self) -> None:
        if self._backend != "picamera2":
            return
        if not self._camera_running:
            self._picamera.start()
            self._camera_running = True

    def _ensure_cv_capture(self) -> None:
        if self._backend != "opencv":
            return
        if not hasattr(self, "_cv_capture"):
            self._cv_capture = cv2.VideoCapture(0)
        if not self._cv_capture.isOpened():
            if not self._cv_capture.open(0):
                raise CameraUnavailableError(
                    "Unable to open camera using OpenCV backend."
                )

    def _stream_loop(self) -> None:
        self._ensure_video_mode()
        with self._stream_lock:
            self._stream_socket = socket.create_connection((self.stream_host, int(self.stream_port)))

        frame_interval = 1.0 / max(self.target_fps, 1)
        try:
            while self._is_streaming:
                frame = self._capture_frame()
                if frame is None:
                    LOGGER.warning("No frame captured; stopping stream loop")
                    break
                self._send_frame(frame)
                time.sleep(frame_interval)
        finally:
            with self._stream_lock:
                if self._stream_socket:
                    try:
                        self._stream_socket.shutdown(socket.SHUT_RDWR)
                    except OSError:
                        pass
                    self._stream_socket.close()
                    self._stream_socket = None
            if self._backend == "picamera2":
                self._camera_running = False
                self._picamera.stop()
            LOGGER.info("Camera stream loop exited")

    def _capture_frame(self) -> Optional[bytes]:
        if self._backend == "picamera2":
            array = self._picamera.capture_array("main")
        else:
            self._ensure_cv_capture()
            success, array = self._cv_capture.read()
            if not success:
                return None
        success, buffer = cv2.imencode(".jpg", array)
        if not success:
            LOGGER.error("Failed to encode frame to JPEG")
            return None
        return buffer.tobytes()

    def _send_frame(self, frame: bytes) -> None:
        header = struct.pack("!I", len(frame))
        with self._stream_lock:
            if not self._stream_socket:
                raise RuntimeError("Stream socket not available")
            self._stream_socket.sendall(header + frame)

    # Legacy command handler retained for backwards compatibility ----------------
    def handle_command(self, command: dict) -> None:
        action = command.get("action")
        if action == "start_stream":
            self.start_stream()
        elif action == "stop_stream":
            self.stop_stream()
        elif action in {"capture", "capture_photo"}:
            filename = command.get("filename")
            target = self.capture_photo(filename)
            LOGGER.info("Image captured at %s", target)
        else:
            LOGGER.warning("Unknown camera action: %s", action)

    def listen_for_commands(self, host: str = "", port: int = 6000) -> None:
        LOGGER.info("Listening for camera commands on %s:%s", host or "0.0.0.0", port)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.bind((host, port))
            server_socket.listen()
            while True:
                conn, addr = server_socket.accept()
                with conn:
                    raw = conn.recv(4096)
                    if not raw:
                        continue
                    command = json.loads(raw.decode("utf-8"))
                    self.handle_command(command)


if __name__ == "__main__":  # pragma: no cover - manual invocation only
    logging.basicConfig(level=logging.INFO)
    controller = CameraController()
    controller.listen_for_commands()