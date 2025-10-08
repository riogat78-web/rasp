from flask import Response
import cv2

class CameraStream:
    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.video_capture = cv2.VideoCapture(self.camera_index)

    def __del__(self):
        if self.video_capture.isOpened():
            self.video_capture.release()

    def get_frame(self):
        success, frame = self.video_capture.read()
        if not success:
            return None
        _, buffer = cv2.imencode('.jpg', frame)
        return buffer.tobytes()

    def stream(self):
        while True:
            frame = self.get_frame()
            if frame is None:
                break
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

def generate_camera_stream():
    camera_stream = CameraStream()
    return Response(camera_stream.stream(), mimetype='multipart/x-mixed-replace; boundary=frame')