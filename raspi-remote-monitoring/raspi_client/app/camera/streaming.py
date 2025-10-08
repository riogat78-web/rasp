import logging
import time
from typing import Optional

from .camera_controller import CameraController


LOGGER = logging.getLogger(__name__)


class VideoStream:
    """Thin wrapper that keeps backwards compatibility with legacy entry-points."""

    def __init__(self, host: Optional[str] = None, port: Optional[int] = None):
        self._controller = CameraController(stream_host=host, stream_port=port)

    def start_stream(self) -> None:
        LOGGER.info("Delegating start_stream to CameraController")
        self._controller.start_stream()

    def stop_stream(self) -> None:
        LOGGER.info("Delegating stop_stream to CameraController")
        self._controller.stop_stream()


def main() -> None:  # pragma: no cover - CLI helper only
    stream = VideoStream()
    try:
        stream.start_stream()
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        stream.stop_stream()


if __name__ == "__main__":  # pragma: no cover
    logging.basicConfig(level=logging.INFO)
    main()