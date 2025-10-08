from websocket import create_connection
import json
import threading

class WebSocketClient:
    def __init__(self, server_url):
        self.server_url = server_url
        self.connection = None
        self.is_running = True

    def connect(self):
        try:
            self.connection = create_connection(self.server_url)
            print("Connected to the server.")
            self.listen_for_messages()
        except Exception as e:
            print(f"Failed to connect to the server: {e}")

    def listen_for_messages(self):
        def run():
            while self.is_running:
                try:
                    message = self.connection.recv()
                    self.handle_message(message)
                except Exception as e:
                    print(f"Error receiving message: {e}")
                    break
        threading.Thread(target=run, daemon=True).start()

    def handle_message(self, message):
        data = json.loads(message)
        command = data.get("command")
        if command:
            self.execute_command(command)

    def execute_command(self, command):
        if command == "take_photo":
            self.take_photo()
        elif command == "start_stream":
            self.start_stream()
        elif command == "stop_stream":
            self.stop_stream()
        else:
            print(f"Unknown command: {command}")

    def take_photo(self):
        print("Taking photo... (implement camera logic here)")

    def start_stream(self):
        print("Starting video stream... (implement streaming logic here)")

    def stop_stream(self):
        print("Stopping video stream... (implement stopping logic here)")

    def send_message(self, message):
        if self.connection:
            self.connection.send(json.dumps(message))

    def close(self):
        self.is_running = False
        if self.connection:
            self.connection.close()
            print("Connection closed.")

# Example usage:
# client = WebSocketClient("ws://localhost:8000/ws")
# client.connect()