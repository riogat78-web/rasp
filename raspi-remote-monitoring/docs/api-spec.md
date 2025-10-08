# API Specification Document

## Overview
This document outlines the API specifications for the Raspberry Pi remote monitoring application. It includes details about the available endpoints, request and response formats, and authentication methods.

## Base URL
The base URL for the API is:
```
http://<server-ip>:<port>/api
```

## Authentication
All API requests require authentication via a Bearer token. The token should be included in the Authorization header of the request.

### Example
```
Authorization: Bearer <your_token>
```

## Endpoints

### 1. Camera Control

#### Start Camera Stream
- **Endpoint:** `/camera/start`
- **Method:** POST
- **Request Body:**
  ```json
  {
    "resolution": "1080p",
    "framerate": 30
  }
  ```
- **Response:**
  - **200 OK**
    ```json
    {
      "message": "Camera stream started successfully."
    }
    ```
  - **400 Bad Request**
    ```json
    {
      "error": "Invalid parameters."
    }
    ```

#### Stop Camera Stream
- **Endpoint:** `/camera/stop`
- **Method:** POST
- **Response:**
  - **200 OK**
    ```json
    {
      "message": "Camera stream stopped successfully."
    }
    ```

#### Capture Photo
- **Endpoint:** `/camera/capture`
- **Method:** POST
- **Response:**
  - **200 OK**
    ```json
    {
      "message": "Photo captured successfully.",
      "photo_url": "<url_to_photo>"
    }
    ```

### 2. Audio Control

#### Start Audio Stream
- **Endpoint:** `/audio/start`
- **Method:** POST
- **Response:**
  - **200 OK**
    ```json
    {
      "message": "Audio stream started successfully."
    }
    ```

#### Stop Audio Stream
- **Endpoint:** `/audio/stop`
- **Method:** POST
- **Response:**
  - **200 OK**
    ```json
    {
      "message": "Audio stream stopped successfully."
    }
    ```

### 3. Command Control

#### Send Command
- **Endpoint:** `/control/send`
- **Method:** POST
- **Request Body:**
  ```json
  {
    "command": "reboot"
  }
  ```
- **Response:**
  - **200 OK**
    ```json
    {
      "message": "Command sent successfully."
    }
    ```
  - **400 Bad Request**
    ```json
    {
      "error": "Invalid command."
    }
    ```

## Error Handling
All error responses will follow the format:
```json
{
  "error": "<error_message>"
}
```

## Rate Limiting
To ensure fair usage, the API enforces rate limiting. Each user is allowed a maximum of 100 requests per minute.

## Conclusion
This API specification provides a comprehensive overview of the endpoints available for controlling the Raspberry Pi camera and audio functionalities. For further details, please refer to the implementation documentation.