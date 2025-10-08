from communications.websocket_client import WebSocketClient
from camera.camera_controller import CameraController
from audio.capture import AudioCapture
from audio.playback import AudioPlayback
from diagnostics.health_monitor import HealthMonitor
import config
import asyncio

class RaspberryPiAgent:
    def __init__(self):
        self.websocket_client = WebSocketClient(config.WEBSOCKET_URL)
        self.camera_controller = CameraController()
        self.audio_capture = AudioCapture()
        self.audio_playback = AudioPlayback()
        self.health_monitor = HealthMonitor()

    async def connect_to_server(self):
        await self.websocket_client.connect()

    async def listen_for_commands(self):
        while True:
            command = await self.websocket_client.receive()
            self.handle_command(command)

    def handle_command(self, command):
        if command['action'] == 'start_camera':
            self.camera_controller.start_stream()
        elif command['action'] == 'stop_camera':
            self.camera_controller.stop_stream()
        elif command['action'] == 'capture_photo':
            self.camera_controller.capture_photo()
        elif command['action'] == 'start_audio_capture':
            self.audio_capture.start()
        elif command['action'] == 'stop_audio_capture':
            self.audio_capture.stop()
        elif command['action'] == 'play_audio':
            self.audio_playback.play(command['audio_file'])
        elif command['action'] == 'health_check':
            health_status = self.health_monitor.check_health()
            self.websocket_client.send({'action': 'health_status', 'status': health_status})

    async def run(self):
        await self.connect_to_server()
        await self.listen_for_commands()

if __name__ == "__main__":
    agent = RaspberryPiAgent()
    asyncio.run(agent.run())