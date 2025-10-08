# Raspberry Pi Remote Monitoring Project

## Overview
The Raspberry Pi Remote Monitoring project allows users to remotely control a Raspberry Pi equipped with a camera and audio functionalities through a web interface. Users can adjust camera settings, capture images, and stream live video while also being able to communicate via audio.

## Features
- Live video streaming from the Raspberry Pi camera.
- Remote control of camera settings and commands through a web interface.
- Audio capture and playback capabilities.
- Real-time communication between users and the Raspberry Pi.

## Project Structure
```
raspi-remote-monitoring/
├── README.md
├── .env.example
├── docs/
│   ├── api-spec.md
│   ├── architecture.md
│   └── deployment-guide.md
├── server/
│   ├── app/
│   ├── static/
│   ├── templates/
│   ├── tests/
│   ├── requirements.txt
│   └── pyproject.toml
├── raspi_client/
│   ├── app/
│   ├── tests/
│   ├── requirements.txt
│   └── setup.cfg
├── deployment/
│   ├── server/
│   └── raspi/
├── scripts/
└── tests/
```

## Setup Instructions

### Prerequisites
- Raspberry Pi 4 with Raspberry Pi OS Bullseye/Bookworm/Trixie
- Python 3.9 or higher
- Camera stack packages:
   ```
   sudo apt-get update
      sudo apt-get install -y python3-picamera2 python3-libcamera python3-opencv python3-pyaudio portaudio19-dev rpicam-apps libcamera-tools
   ```
- Additional libraries and dependencies (see `server/pyproject.toml` and `raspi_client/requirements.txt`)

### Environment Configuration
1. Copy the `.env.example` file to `.env` and fill in the necessary environment variables.
2. Ensure that the Raspberry Pi has access to the internet.

### Server Setup
1. Navigate to the `server` directory.
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the server:
   ```
   python -m app.main
   ```

### Raspberry Pi Client Setup
1. Navigate to the `raspi_client` directory.
2. (Optional but recommended) create and activate a virtual environment.
3. Install the required Python dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Make sure the environment variables defined in `.env` (e.g. `SERVER_URL`, `CAMERA_STREAM_HOST`, `CAMERA_STREAM_PORT`) point to your FastAPI server.
5. If you are using a Raspberry Pi, confirm that `python3-opencv`, `python3-picamera2`, and `python3-pyaudio` import correctly:
   ```
   python -c "import cv2, picamera2, pyaudio"
   ```
   On development machines, the pip-installed wheels will satisfy these dependencies.
6. Run the client:
   ```
   python -m app.agent
   ```

## Usage Guidelines
- Access the web interface by navigating to `http://<server-ip>:<port>` in your web browser.
- Use the dashboard to control the camera and audio functionalities.
- Ensure that the Raspberry Pi is connected and running the client application to receive commands.

## Documentation
For detailed API specifications, architecture overview, and deployment guides, refer to the documents in the `docs` directory. 

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.