# Day 2 — Pipeline Development

## Goal
Build entry camera analytics pipeline for:
- person detection
- tracking
- entry/exit counting
- event generation

## Planned Pipeline
Video
→ YOLOv8 Detection
→ ByteTrack Tracking
→ Line Crossing Logic
→ Event JSON Generation

## Key Focus
- avoid double counting
- stable tracking IDs
- modular architecture
- reusable pipeline for multiple stores