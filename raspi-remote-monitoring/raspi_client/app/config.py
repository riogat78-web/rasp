import os

class Config:
    """Configuration settings for the Raspberry Pi client."""
    
    # Server settings
    SERVER_URL = os.getenv('SERVER_URL', 'http://localhost:5000')
    WEBSOCKET_URL = os.getenv('WEBSOCKET_URL', 'ws://localhost:5000/ws')
    
    # Camera settings
    CAMERA_RESOLUTION = os.getenv('CAMERA_RESOLUTION', '640x480')
    CAMERA_FPS = int(os.getenv('CAMERA_FPS', 30))
    CAMERA_STREAM_HOST = os.getenv('CAMERA_STREAM_HOST')
    CAMERA_STREAM_PORT = int(os.getenv('CAMERA_STREAM_PORT', 8554))
    CAMERA_CAPTURE_DIR = os.getenv('CAMERA_CAPTURE_DIR', '~/raspi_captures')
    
    # Audio settings
    AUDIO_SAMPLE_RATE = int(os.getenv('AUDIO_SAMPLE_RATE', 44100))
    AUDIO_CHANNELS = int(os.getenv('AUDIO_CHANNELS', 2))
    
    # Logging settings
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Health monitoring settings
    HEALTH_CHECK_INTERVAL = int(os.getenv('HEALTH_CHECK_INTERVAL', 60))  # in seconds

    @staticmethod
    def init_app(app):
        """Initialize the app with the configuration."""
        pass  # Additional initialization can be added here if needed.