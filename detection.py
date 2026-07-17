
from ultralytics import YOLO
import numpy as np

model = YOLO("best.pt")

def detect_particles(image_np):
    results = model(image_np)[0]
    annotated = results.plot()
    boxes = []
    for box in results.boxes:
        x1,y1,x2,y2 = box.xyxy[0].tolist()
        area = (x2-x1)*(y2-y1)
        boxes.append({"box": (int(x1), int(y1), int(x2-x1), int(y2-y1)), "area": int(area)})
    return {"annotated": annotated, "boxes": boxes}
