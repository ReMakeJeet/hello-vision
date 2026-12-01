import cv2
from ultralytics import YOLO

# 1. Load the OpenVINO-optimized model we just exported
# We explicitly tell it to use your Intel GPU!
model = YOLO("yolo11n_openvino_model/")

# 2. Connect to the live RTSP stream
cap = cv2.VideoCapture("rtsp://localhost:8554/test")

if not cap.isOpened():
    print("Could not open stream 😢")
    exit()

print("Stream opened! Running inference on Intel GPU. Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Stream ended")
        break

    # 3. RUN YOLO (The magic line)
    # device="intel:gpu" forces OpenVINO to use your Arc GPU
    # verbose=False stops it from printing to the console every frame
    results = model(frame, device="intel:gpu", verbose=False)

    # 4. Draw the boxes
    # Ultralytics gives us a beautiful .plot() function that draws boxes, 
    # labels, and confidence scores automatically.
    annotated_frame = results[0].plot()

    # 5. Show it!
    cv2.imshow("Day 2: The Computer Sees!", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()