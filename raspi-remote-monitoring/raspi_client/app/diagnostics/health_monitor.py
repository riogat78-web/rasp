import os
import psutil
import time
import requests

class HealthMonitor:
    def __init__(self, server_url):
        self.server_url = server_url

    def check_cpu_usage(self):
        cpu_usage = psutil.cpu_percent(interval=1)
        return cpu_usage

    def check_memory_usage(self):
        memory_info = psutil.virtual_memory()
        memory_usage = memory_info.percent
        return memory_usage

    def check_disk_usage(self):
        disk_info = psutil.disk_usage('/')
        disk_usage = disk_info.percent
        return disk_usage

    def report_health(self):
        health_data = {
            'cpu_usage': self.check_cpu_usage(),
            'memory_usage': self.check_memory_usage(),
            'disk_usage': self.check_disk_usage()
        }
        try:
            response = requests.post(f"{self.server_url}/api/health", json=health_data)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error reporting health: {e}")

    def run(self):
        while True:
            self.report_health()
            time.sleep(10)  # Report health every 10 seconds

if __name__ == "__main__":
    server_url = os.getenv("SERVER_URL", "http://localhost:8000")
    health_monitor = HealthMonitor(server_url)
    health_monitor.run()