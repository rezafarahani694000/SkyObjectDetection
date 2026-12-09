
from ultralytics import YOLO
import pandas as pd

print("Loading model...")

model = YOLO("yolov8n.pt")

image_path = "sky.jpg"

results = model.predict(
    source=image_path,
    imgsz=640,
    device="cpu",
    conf=0.20,
    iou=0.10,
    max_det=50,
    verbose=False
)

result = results[0]
result.save(filename="sky_detected.jpg")

data = []

for box in result.boxes:
    class_id = int(box.cls.item())
    name = model.names[class_id]
    confidence = float(box.conf.item())

    x1, y1, x2, y2 = box.xyxy[0].tolist()

    data.append({
        "Class": name,
        "Confidence": round(confidence, 4),
        "X1": round(x1, 2),
        "Y1": round(y1, 2),
        "X2": round(x2, 2),
        "Y2": round(y2, 2)
    })

report = pd.DataFrame(data)
report.to_csv(
    "detection_report.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nDetection Summary")
print("-----------------")
print("Total objects:", len(data))

print(report.to_string(index=False))

print("\nSaved: sky_detected.jpg")
print("Saved: detection_report.csv")
