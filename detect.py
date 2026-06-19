from ultralytics import YOLO

# Load pretrained model
model = YOLO("yolov8n.pt")

# Run detection
results = model("https://ultralytics.com/images/bus.jpg")

# Save result image
for r in results:
    r.save(filename="results.jpg")

print("Detection completed!")