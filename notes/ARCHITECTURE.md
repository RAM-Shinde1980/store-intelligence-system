# System Architecture

## Pipeline
Video
→ YOLOv8 Detection
→ ByteTrack Tracking
→ Event Generation
→ FastAPI
→ SQLite
→ Dashboard

## Camera Types
- Entry cameras
- Zone cameras
- Billing cameras

## Key Design Decisions
- Used YOLOv8n for speed/performance balance
- Used SQLite for hackathon simplicity
- Used Docker for reproducibility
- Used event-driven architecture