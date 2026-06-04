from ultralytics import YOLO
import cv2

# Load YOLO model
model = YOLO("yolov8n.pt")


def detect_people(frame):

    results = model.track(
        frame,
        persist=True,
        classes=[0]
    )

    detections = []

    person_count = 0

    for result in results:

        if result.boxes is None:
            continue

        for box in result.boxes:

            cls = int(box.cls[0])

            # PERSON CLASS ONLY
            if cls == 0:

                person_count += 1

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )

                # TRACK ID
                track_id = -1

                if box.id is not None:
                    track_id = int(box.id[0])

                detections.append({
                    "id": track_id,
                    "bbox": [x1, y1, x2, y2]
                })

                # DRAW RECTANGLE
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                # PERSON LABEL
                cv2.putText(
                    frame,
                    f"Person ID: {track_id}",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

    # TOTAL COUNT DISPLAY
    cv2.putText(
        frame,
        f"People Count: {person_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        3
    )

    return frame, detections, person_count