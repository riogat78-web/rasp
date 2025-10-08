from queue import Queue
from threading import Lock

class CommandQueue:
    def __init__(self):
        self.queue = Queue()
        self.lock = Lock()

    def add_command(self, command):
        with self.lock:
            self.queue.put(command)

    def get_command(self):
        with self.lock:
            if not self.queue.empty():
                return self.queue.get()
            return None

    def is_empty(self):
        with self.lock:
            return self.queue.empty()

    def clear(self):
        with self.lock:
            while not self.queue.empty():
                self.queue.get()