import cv2
from fastapi import FastAPI
from fastapi.responses import StreamingResponse, HTMLResponse
from ultralytics import YOLO
import threading
import time

app = FastAPI()

# 1. Load the OpenVINO model (notice we use "xpu" now!)
# We run it on the CPU first just to load it, but it will use GPU during inference.
model = YOLO("yolo11n_openvino_model/")

# 2. Connect to the RTSP stream
RTSP_URL = "rtsp://localhost:8554/test"
cap = cv2.VideoCapture(RTSP_URL)

# 3. The Frame Generator
# This is the magic. It yields JPEG images continuously.
def generate_frames():
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Stream dropped!")
            time.sleep(1)
            continue

        # Run YOLO on the frame using your Intel GPU!
        results = model(frame, device="xpu", verbose=False)
        annotated_frame = results[0].plot()

        # Encode the frame as a JPEG
        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        if not ret:
            continue
            
        frame_bytes = buffer.tobytes()

        # Yield the frame in the format the browser expects for MJPEG
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

# 4. The Video Route
@app.get("/video")
def video_feed():
    return StreamingResponse(generate_frames(), media_type="multipart/x-mixed-replace; boundary=frame")

# 5. The HTML Route
@app.get("/")
def index():
    # We return a simple HTML string. Notice the <img> tag points to our /video route!
    html_content = """
    <html>
        <head>
            <title>Hello Vision Dashboard</title>
        </head>
        <body style="background-color: #1e1e1e; color: white; text-align: center; font-family: sans-serif;">
            <h1>🟩 Live AI Camera Feed</h1>
            <img src="/video" width="800" />
            <p>Powered by FastAPI + YOLO + OpenVINO</p>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content)