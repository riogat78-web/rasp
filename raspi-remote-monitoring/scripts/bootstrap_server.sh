#!/bin/bash

# Update package list and upgrade installed packages
sudo apt-get update
sudo apt-get upgrade -y

# Install necessary packages
sudo apt-get install -y python3 python3-pip python3-venv nginx

# Create a virtual environment for the server
python3 -m venv /opt/raspi-remote-monitoring/venv

# Activate the virtual environment
source /opt/raspi-remote-monitoring/venv/bin/activate

# Install Python dependencies
pip install -r /opt/raspi-remote-monitoring/server/requirements.txt

# Set up Nginx configuration
sudo cp /opt/raspi-remote-monitoring/deployment/server/nginx.conf /etc/nginx/sites-available/raspi-remote-monitoring
sudo ln -s /etc/nginx/sites-available/raspi-remote-monitoring /etc/nginx/sites-enabled/

# Test Nginx configuration
sudo nginx -t

# Restart Nginx to apply changes
sudo systemctl restart nginx

# Set up systemd service for the server
sudo cp /opt/raspi-remote-monitoring/deployment/server/systemd/telepresence-server.service /etc/systemd/system/
sudo systemctl enable telepresence-server.service
sudo systemctl start telepresence-server.service

echo "Server setup completed successfully."