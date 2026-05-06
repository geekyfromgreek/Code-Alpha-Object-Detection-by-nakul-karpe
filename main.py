# ============================================
# CodeAlpha - Real Time Object Detection
# Using YOLOv8 + OpenCV + cvzone
# ============================================

import cv2
import math
from ultralytics import YOLO
from cvzone import cornerRect, putTextRect

# --- Load the class names from coco.txt ---
# coco.txt has all 80 object names that YOLOv8 can detect
with open("coco.txt", "r") as file:
    class_names = file.read().splitlines()

# --- Load YOLOv8 nano model ---
# using nano model because it's fast and lightweight
# it will auto-download yolov8n.pt on first run if not present
model = YOLO("yolov8n.pt")

# --- Start the webcam ---
# On Windows, cv2.CAP_DSHOW often works better
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    print("Webcam 0 with DSHOW not found, trying index 1...")
    cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

# Fallback to default backend if DSHOW fails
if not cap.isOpened():
    print("DSHOW failed, trying default backend...")
    cap = cv2.VideoCapture(0)

# set the resolution to 1280x720 for better quality
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# final check if webcam opened properly
if not cap.isOpened():
    print("-" * 40)
    print("ERROR: COULD NOT OPEN ANY WEBCAM!")
    print("1. Check if your webcam is plugged in.")
    print("2. Close any other apps using the camera (Zoom, Teams, etc.)")
    print("-" * 40)
    exit()

print("Webcam started successfully!")
print("Press 'q' to quit the program.")
print("-" * 40)

# --- Main detection loop ---
while True:
    success, frame = cap.read()

    # if frame not captured, skip
    if not success:
        print("Failed to grab frame, retrying...")
        continue

    # run YOLOv8 detection on the frame
    # stream=True makes it memory efficient for video
    results = model(frame, stream=True)

    # loop through each result
    for result in results:
        # get all the bounding boxes
        boxes = result.boxes

        for box in boxes:
            # --- Get bounding box coordinates ---
            # xyxy gives us [x1, y1, x2, y2] format
            x1, y1, x2, y2 = box.xyxy[0]

            # convert to integers so we can draw on the frame
            x1 = int(x1)
            y1 = int(y1)
            x2 = int(x2)
            y2 = int(y2)

            # width and height of the bounding box
            w = x2 - x1
            h = y2 - y1

            # --- Get confidence score ---
            confidence = box.conf[0]
            confidence = math.ceil(confidence * 100)  # convert to percentage

            # --- Get class name ---
            class_id = int(box.cls[0])
            detected_class = class_names[class_id]

            # only show detections with confidence > 50%
            if confidence > 50:
                # draw fancy corner rectangle using cvzone
                cornerRect(frame, (x1, y1, w, h), l=30, t=5, rt=1,
                           colorR=(255, 0, 255), colorC=(0, 255, 0))

                # put the label text above the bounding box
                label = f"{detected_class} {confidence}%"
                putTextRect(frame, label, (max(0, x1), max(35, y1 - 10)),
                            scale=1, thickness=2,
                            colorR=(255, 0, 255), colorT=(255, 255, 255),
                            offset=5)

    # show the output frame
    cv2.imshow("CodeAlpha - Object Detection", frame)

    # press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# --- Cleanup ---
cap.release()
cv2.destroyAllWindows()
print("Program ended. Webcam released.")
