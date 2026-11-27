import cv2

cap = cv2.VideoCapture("rtsp://localhost:8554/test")

if not cap.isOpened():
    print("Could not open stream 😢")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Stream ended")
        break
    cv2.imshow("My first stream", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()