# raspi_client/app/audio/__init__.py

# This file initializes the audio module for the Raspberry Pi client application. 
# It can be used to import audio-related functionalities from this module. 

from .capture import AudioCapture
from .playback import AudioPlayback

__all__ = ['AudioCapture', 'AudioPlayback']