from ultralytics import YOLO

# Load model
model = YOLO("yolov8n.pt")

# Run detection
results = model("https://ultralytics.com/images/bus.jpg")

print("YOLOv8 working successfully!")