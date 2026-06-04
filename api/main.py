from fastapi import FastAPI
import json
import os

app = FastAPI()

EVENT_FILE = "data/output/events.jsonl"


# =========================
# HEALTH CHECK
# =========================
@app.get("/health")
def health():
    return {"status": "running"}


# =========================
# GET EVENTS
# =========================
@app.get("/events")
def get_events():

    events = []

    if not os.path.exists(EVENT_FILE):
        return {"events": events}

    with open(EVENT_FILE, "r") as f:

        for line in f:

            if not line.strip():
                continue

            try:
                events.append(json.loads(line.strip()))

            except:
                continue

    return {"events": events}


# =========================
# GET METRICS
# =========================
@app.get("/metrics")
def get_metrics():

    entries = 0
    exits = 0

    if not os.path.exists(EVENT_FILE):

        return {
            "entries": 0,
            "exits": 0,
            "inside": 0
        }

    with open(EVENT_FILE, "r") as f:

        for line in f:

            if not line.strip():
                continue

            try:
                data = json.loads(line)

                if data.get("event") == "ENTRY":
                    entries += 1

                elif data.get("event") == "EXIT":
                    exits += 1

            except:
                continue

    inside = entries - exits

    return {
        "entries": entries,
        "exits": exits,
        "inside": inside
    }