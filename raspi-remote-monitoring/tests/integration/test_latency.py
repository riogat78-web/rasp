import time
import requests
import unittest

class TestLatency(unittest.TestCase):
    SERVER_URL = "http://localhost:8000"  # Update with your server URL

    def test_latency(self):
        start_time = time.time()
        response = requests.get(f"{self.SERVER_URL}/api/ping")  # Assuming there's a ping endpoint
        latency = time.time() - start_time

        self.assertEqual(response.status_code, 200)
        self.assertLess(latency, 1.0, "Latency is too high!")  # Adjust threshold as necessary

if __name__ == "__main__":
    unittest.main()