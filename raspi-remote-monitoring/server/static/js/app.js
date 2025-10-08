// This file contains the JavaScript code for the web application, handling user interactions and API calls.

document.addEventListener('DOMContentLoaded', function() {
    const videoElement = document.getElementById('live-video');
    const captureButton = document.getElementById('capture-button');
    const audioButton = document.getElementById('audio-button');
    const settingsForm = document.getElementById('camera-settings-form');

    // Initialize WebSocket connection
    const socket = new WebSocket('ws://localhost:8000/ws');

    socket.onopen = function() {
        console.log('WebSocket connection established');
    };

    socket.onmessage = function(event) {
        const message = JSON.parse(event.data);
        handleServerMessage(message);
    };

    socket.onclose = function() {
        console.log('WebSocket connection closed');
    };

    // Function to handle messages from the server
    function handleServerMessage(message) {
        if (message.type === 'video-stream') {
            videoElement.src = URL.createObjectURL(message.data);
        } else if (message.type === 'audio-stream') {
            // Handle audio stream if needed
        }
    }

    // Capture photo button click event
    captureButton.addEventListener('click', function() {
        socket.send(JSON.stringify({ action: 'capture' }));
    });

    // Audio control button click event
    audioButton.addEventListener('click', function() {
        socket.send(JSON.stringify({ action: 'toggle-audio' }));
    });

    // Camera settings form submission
    settingsForm.addEventListener('submit', function(event) {
        event.preventDefault();
        const formData = new FormData(settingsForm);
        const settings = {};
        formData.forEach((value, key) => {
            settings[key] = value;
        });
        socket.send(JSON.stringify({ action: 'update-settings', settings: settings }));
    });
});