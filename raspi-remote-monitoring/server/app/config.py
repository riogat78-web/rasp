import os

class Config:
    DEBUG = os.getenv('DEBUG', 'False') == 'True'
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    SECRET_KEY = os.getenv('SECRET_KEY', 'your_secret_key_here')
    
    # Database configuration
    DATABASE_URI = os.getenv('DATABASE_URI', 'sqlite:///app.db')
    
    # Camera settings
    CAMERA_RESOLUTION = os.getenv('CAMERA_RESOLUTION', '640x480')
    CAMERA_FPS = int(os.getenv('CAMERA_FPS', 30))
    
    # Audio settings
    AUDIO_SAMPLE_RATE = int(os.getenv('AUDIO_SAMPLE_RATE', 44100))
    AUDIO_CHANNELS = int(os.getenv('AUDIO_CHANNELS', 2))
    
    # WebSocket settings
    WEBSOCKET_URL = os.getenv('WEBSOCKET_URL', 'ws://localhost:8000/ws')
    
    # Logging configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')