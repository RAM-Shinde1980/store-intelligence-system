def detect_queue(detections):

    queue_count = len(detections)

    if queue_count >= 3:
        return True, queue_count

    return False, queue_count