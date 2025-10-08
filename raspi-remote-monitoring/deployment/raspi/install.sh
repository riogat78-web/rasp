#!/bin/bash

# Update the package list
sudo apt-get update

# Upgrade existing packages
sudo apt-get upgrade -y

# Install necessary dependencies
sudo apt-get install -y python3 python3-pip python3-dev python3-venv portaudio19-dev

# Install additional libraries for camera and audio functionalities
sudo apt-get install -y libatlas-base-dev libavcodec-dev libavformat-dev libswscale-dev
sudo apt-get install -y python3-libcamera python3-picamera2 python3-opencv python3-pyaudio rpicam-apps libcamera-tools

# Create a virtual environment for the Raspberry Pi client
python3 -m venv ~/raspi_client_env

# Activate the virtual environment
source ~/raspi_client_env/bin/activate

# Install the required Python packages (picamera2 provided by apt)
pip install -r ~/raspi_client/requirements.txt

# Set up the systemd service for the Raspberry Pi client
sudo cp ~/raspi_client/deployment/raspi/systemd/telepresence-agent.service /etc/systemd/system/
sudo systemctl enable telepresence-agent.service
sudo systemctl start telepresence-agent.service

# Print completion message
echo "Raspberry Pi client setup is complete. The service is now running."