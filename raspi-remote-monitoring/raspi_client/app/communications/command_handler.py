from raspi_client.app.communications.websocket_client import WebSocketClient
from raspi_client.app.camera.camera_controller import CameraController
from raspi_client.app.audio.capture import AudioCapture
from raspi_client.app.audio.playback import AudioPlayback

class CommandHandler:
    def __init__(self, websocket_url):
        self.websocket_client = WebSocketClient(websocket_url)
        self.camera_controller = CameraController()
        self.audio_capture = AudioCapture()
        self.audio_playback = AudioPlayback()

    def start(self):
        self.websocket_client.connect()
        self.websocket_client.on_message = self.handle_command

    def handle_command(self, message):
        command = message.get("command")
        if command == "start_camera":
            self.camera_controller.start_stream()
        elif command == "stop_camera":
            self.camera_controller.stop_stream()
        elif command == "capture_photo":
            self.camera_controller.capture_photo()
        elif command == "start_audio_capture":
            self.audio_capture.start_capture()
        elif command == "stop_audio_capture":
            self.audio_capture.stop_capture()
        elif command == "play_audio":
            audio_file = message.get("audio_file")
            self.audio_playback.play(audio_file)
        else:
            print(f"Unknown command: {command}")

    def stop(self):
        self.websocket_client.disconnect()
        self.camera_controller.stop_stream()
        self.audio_capture.stop_capture()