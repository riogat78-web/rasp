from pydub import AudioSegment
from pydub.playback import play
import os

class AudioPlayback:
    def __init__(self, audio_file_path):
        self.audio_file_path = audio_file_path

    def play_audio(self):
        if os.path.exists(self.audio_file_path):
            audio = AudioSegment.from_file(self.audio_file_path)
            play(audio)
        else:
            raise FileNotFoundError(f"The audio file {self.audio_file_path} does not exist.")

if __name__ == "__main__":
    # Example usage
    audio_file = "path/to/your/audio/file.mp3"  # Replace with your audio file path
    playback = AudioPlayback(audio_file)
    try:
        playback.play_audio()
    except Exception as e:
        print(f"An error occurred: {e}")