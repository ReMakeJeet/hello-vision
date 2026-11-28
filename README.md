# hello-vision 🪟

A minimal "Hello World" for real-time computer vision pipelines.

## What it does
- FFmpeg loops an MP4 into a local RTSP server (MediaMTX) on port 8554
- OpenCV reads the RTSP stream and displays it in a window
- Proves the full pipeline: file → FFmpeg → RTSP → OpenCV → screen

## Architecture
sample.mp4 → FFmpeg (-re -stream_loop -1) → rtsp://localhost:8554/test → OpenCV VideoCapture → cv2.imshow

## Run
1. Start MediaMTX: `C:\Tools\mediamtx.exe`
2. Start FFmpeg: `ffmpeg -re -stream_loop -1 -i sample.mp4 -c copy -f rtsp rtsp://localhost:8554/test`
3. Activate venv, then: `python see.py`
4. Press `q` to quit.

## Status
✅ Day 1 — First live RTSP frame on screen