import pyaudio
import wave

class AudioCapture:
    def __init__(self, chunk=1024, format=pyaudio.paInt16, channels=1, rate=44100):
        self.chunk = chunk
        self.format = format
        self.channels = channels
        self.rate = rate
        self.p = pyaudio.PyAudio()
        self.stream = None

    def start_capture(self):
        self.stream = self.p.open(format=self.format,
                                   channels=self.channels,
                                   rate=self.rate,
                                   input=True,
                                   frames_per_buffer=self.chunk)
        print("Audio capture started.")

    def stop_capture(self):
        if self.stream is not None:
            self.stream.stop_stream()
            self.stream.close()
            self.stream = None
            print("Audio capture stopped.")

    def record(self, duration):
        frames = []
        self.start_capture()
        print(f"Recording for {duration} seconds...")
        for _ in range(0, int(self.rate / self.chunk * duration)):
            data = self.stream.read(self.chunk)
            frames.append(data)
        self.stop_capture()
        return frames

    def save_recording(self, frames, filename):
        with wave.open(filename, 'wb') as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(self.p.get_sample_size(self.format))
            wf.setframerate(self.rate)
            wf.writeframes(b''.join(frames))
        print(f"Recording saved as {filename}.")

    def __del__(self):
        if self.stream is not None:
            self.stop_capture()
        self.p.terminate()