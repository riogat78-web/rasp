from flask import Blueprint, Response
import pyaudio
import wave

audio_stream_bp = Blueprint('audio_stream', __name__)

# Audio configuration
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

audio = pyaudio.PyAudio()

# Start audio stream
stream = audio.open(format=FORMAT, channels=CHANNELS,
                    rate=RATE, input=True,
                    frames_per_buffer=CHUNK)

def generate_audio_stream():
    while True:
        data = stream.read(CHUNK)
        yield data

@audio_stream_bp.route('/audio_stream')
def audio_stream():
    return Response(generate_audio_stream(),
                    mimetype='audio/x-wav')

def stop_audio_stream():
    stream.stop_stream()
    stream.close()
    audio.terminate()