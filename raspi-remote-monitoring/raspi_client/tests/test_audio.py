import unittest
from raspi_client.app.audio.capture import AudioCapture
from raspi_client.app.audio.playback import AudioPlayback

class TestAudioFunctionality(unittest.TestCase):

    def setUp(self):
        self.audio_capture = AudioCapture()
        self.audio_playback = AudioPlayback()

    def test_audio_capture_start(self):
        self.audio_capture.start()
        self.assertTrue(self.audio_capture.is_recording)

    def test_audio_capture_stop(self):
        self.audio_capture.start()
        self.audio_capture.stop()
        self.assertFalse(self.audio_capture.is_recording)

    def test_audio_playback_start(self):
        self.audio_playback.start()
        self.assertTrue(self.audio_playback.is_playing)

    def test_audio_playback_stop(self):
        self.audio_playback.start()
        self.audio_playback.stop()
        self.assertFalse(self.audio_playback.is_playing)

    def test_audio_capture_and_playback(self):
        self.audio_capture.start()
        self.audio_playback.start()
        self.assertTrue(self.audio_capture.is_recording)
        self.assertTrue(self.audio_playback.is_playing)
        self.audio_capture.stop()
        self.audio_playback.stop()
        self.assertFalse(self.audio_capture.is_recording)
        self.assertFalse(self.audio_playback.is_playing)

if __name__ == '__main__':
    unittest.main()