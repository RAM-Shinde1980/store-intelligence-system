from analytics.heatmap import update_heatmap
from analytics.queue_detector import detect_queue
from analytics.zone_analytics import get_zone

import cv2
import os
from ultralytics import YOLO

print("Starting Multi-Camera AI Pipeline...")

# Load YOLO model
model = YOLO("yolov8n.pt")

# Video folder
VIDEO_FOLDER = "data/videos"

# Get all mp4 videos
video_files = [f for f in os.listdir(VIDEO_FOLDER) if f.endswith(".mp4")]

print(f"Found {len(video_files)} videos")

# Process each camera
for video_name in video_files:

    video_path = os.path.join(VIDEO_FOLDER, video_name)

    print(f"\nProcessing Camera: {video_name}")

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"ERROR opening {video_name}")
        continue

    frame_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        # Skip frames for speed
        if frame_count % 10 != 0:
            continue

        # Run YOLO
        results = model(frame)

        detections = []
        person_count = 0

        # Process detections
        for result in results:

            boxes = result.boxes

            for box in boxes:

                cls = int(box.cls[0])

                class_name = model.names[cls]

                confidence = float(box.conf[0])

                # ONLY detect persons
                if class_name != "person":
                    continue

                # Ignore low confidence
                if confidence < 0.50:
                    continue

                person_count += 1

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                detections.append({
                    "id": person_count,
                    "bbox": [x1, y1, x2, y2]
                })

                # Draw person box
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (255, 0, 0),
                    2
                )

                # Person label
                cv2.putText(
                    frame,
                    f"Person {person_count}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 0, 0),
                    2
                )

                # Zone Analytics
                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2

                zone = get_zone(center_x, center_y)

                print(f"Person {person_count} in {zone}")

                # Draw zone text
                cv2.putText(
                    frame,
                    zone,
                    (x1, y2 + 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

                # Heatmap update
                update_heatmap(center_x, center_y)

        # Queue Detection
        queue_detected, queue_count = detect_queue(detections)

        print(f"Queue Count: {queue_count}")

        # Display counts
        cv2.putText(
            frame,
            f"People Count: {person_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Queue Count: {queue_count}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

        # Queue Alert
        if queue_detected:

            cv2.putText(
                frame,
                "QUEUE DETECTED",
                (20, 130),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )

        # Show frame
        cv2.imshow(video_name, frame)

        # Press q to quit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

print("\nAll cameras processed.")