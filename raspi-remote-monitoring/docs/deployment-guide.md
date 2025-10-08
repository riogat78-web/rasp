# Deployment Guide for Raspberry Pi Remote Monitoring Application

## Overview

This deployment guide provides step-by-step instructions for setting up the Raspberry Pi Remote Monitoring application. The application consists of a server that communicates with a Raspberry Pi client equipped with a camera and audio functionalities. Users can access the server through a web interface to control the camera and audio settings remotely.

## Prerequisites

Before deploying the application, ensure you have the following:

- A Raspberry Pi 4 with Raspbian OS installed.
- A computer to host the server application.
- Basic knowledge of command-line operations.
- Python 3.x installed on both the server and Raspberry Pi.
- Docker and Docker Compose installed on the server (if using Docker for deployment).

## Server Deployment

### Step 1: Clone the Repository

Clone the repository containing the application code to your server.

```bash
git clone https://github.com/yourusername/raspi-remote-monitoring.git
cd raspi-remote-monitoring
```

### Step 2: Set Up Environment Variables

Copy the `.env.example` file to create your own `.env` file.

```bash
cp .env.example .env
```

Edit the `.env` file to configure the necessary environment variables, such as database connections and API keys.

### Step 3: Install Dependencies

Navigate to the server directory and install the required Python packages.

```bash
cd server
pip install -r requirements.txt
```

### Step 4: Configure Nginx (Optional)

If you are using Nginx as a reverse proxy, configure it by editing the `nginx.conf` file located in the `deployment/server` directory. Ensure that the server block points to the correct port where your application will run.

### Step 5: Start the Server

You can start the server using the following command:

```bash
python app/main.py
```

Alternatively, if you are using Docker, navigate to the `deployment/server` directory and run:

```bash
docker-compose up -d
```

### Step 6: Verify Server Operation

Open a web browser and navigate to `http://your-server-ip:port` to verify that the server is running and accessible.

## Raspberry Pi Client Deployment

### Step 1: Prepare the Raspberry Pi

Ensure your Raspberry Pi is connected to the internet and has the necessary peripherals (camera, microphone, etc.) connected. Modern Raspberry Pi OS releases (Bullseye/Bookworm/Trixie) ship with the new `rpicam`/libcamera stack enabled by default, so you will no longer find the legacy "Camera" toggle in `raspi-config`. Instead, install the rpicam tools and verify that the camera is detected:

```bash
sudo apt-get update
sudo apt-get install -y python3-picamera2 python3-libcamera python3-opencv python3-pyaudio portaudio19-dev rpicam-apps libcamera-tools
rpicam-hello --list-cameras
```

If the last command lists at least one camera, the hardware is ready. To run a quick manual preview you can use:

```bash
rpicam-hello
```

### Step 2: Clone the Client Repository

Clone the repository on your Raspberry Pi.

```bash
git clone https://github.com/yourusername/raspi-remote-monitoring.git
cd raspi-remote-monitoring/raspi_client
```

### Step 3: Install Dependencies

Install the required Python packages for the Raspberry Pi client. The `picamera2`, `cv2`, and `pyaudio` modules are provided via the apt packages installed in Step 1, so `pip` will skip rebuilding them. On non-Raspberry Pi platforms, the optional wheels listed in `requirements.txt` will be installed automatically.

```bash
pip install -r requirements.txt
```

### Step 4: Configure the Client

Edit the `config.py` file in the `raspi_client/app` directory (or set environment variables) to define the server URL and camera streaming parameters. For rpicam/Picamera2 streaming you should provide:

- `SERVER_URL` / `WEBSOCKET_URL` pointing to your server instance.
- `CAMERA_STREAM_HOST` and `CAMERA_STREAM_PORT` – the host/port the Raspberry Pi should push MJPEG frames to.
- Optional `CAMERA_CAPTURE_DIR`, `CAMERA_RESOLUTION`, and `CAMERA_FPS` values.

### Step 5: Start the Client

You can start the Raspberry Pi client using the following command:

```bash
python app/agent.py
```

Alternatively, if you are using systemd, you can enable and start the service:

```bash
sudo systemctl enable telepresence-agent
sudo systemctl start telepresence-agent
```

### Step 6: Verify Client Operation

Check the logs to ensure the Raspberry Pi client is successfully connecting to the server. You can use the following command:

```bash
journalctl -u telepresence-agent.service -f
```

## Conclusion

You have successfully deployed the Raspberry Pi Remote Monitoring application. Users can now access the web interface to control the camera and audio functionalities remotely. For further assistance, refer to the API specifications and architecture documents in the `docs` directory.