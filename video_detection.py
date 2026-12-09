
from ultralytics import YOLO
import cv2
from pathlib import Path

print("Loading YOLO model...")

model = YOLO("yolov8n.pt")

video_path = "sky_video.mp4"
output_path = "video_detected.mp4"

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    raise ValueError("Cannot open video file")

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

writer = cv2.VideoWriter(
    output_path,
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps if fps > 0 else 25,
    (width, height)
)

frame_number = 0
total_detections = 0

print("Processing video...")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    results = model.predict(
        source=frame,
        imgsz=416,
        device="cpu",
        conf=0.20,
        iou=0.10,
        verbose=False
    )

    result = results[0]
    annotated = result.plot()

    total_detections += len(result.boxes)

    writer.write(annotated)

    frame_number += 1

    if frame_number % 30 == 0:
        print("Processed frames:", frame_number)

cap.release()
writer.release()

print("\nVideo processing completed!")
print("Total frames:", frame_number)
print("Total detections:", total_detections)
print("Output:", output_path)
