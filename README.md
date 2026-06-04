# 🛍️ Retail Intelligence System (AI CCTV Analytics)

# AI Store Intelligence System

## Overview

This project is an AI-powered Store Intelligence System developed for the Purplle Tech Challenge 2026 Round 2.

The system processes multi-camera CCTV footage and performs:

* Person Detection
* Multi-Camera Monitoring
* Queue Detection
* Zone Analytics
* Heatmap Analytics
* Real-Time Store Insights

## Technologies Used

* Python
* YOLOv8
* OpenCV
* FastAPI
* Docker
* Pandas

## Features

### Multi-Camera Pipeline

Supports multiple CCTV camera streams simultaneously.

### Person Detection

YOLOv8-based real-time person detection.

### Queue Analytics

Detects queue formation and customer crowding.

### Zone Analytics

Tracks customer movement across different store zones.

### Heatmap Generation

Generates store activity heatmaps.

## Project Structure

pipeline/
analytics/
api/
data/

## Run Locally

```bash
python pipeline/run_pipeline.py
```

## Docker Support

Docker configuration included for containerized deployment.

## Challenge Submission

Built for Purplle Tech Challenge 2026 Round 2.


## 🚀 Overview
This project analyzes retail CCTV video using AI to detect people, track movement, and generate real-time store analytics.

---

## 🧠 Features
- Person detection using YOLOv8
- Multi-object tracking (ByteTrack)
- Entry / Exit detection
- Dwell time calculation
- Real-time analytics dashboard
- REST API backend (FastAPI)
- Dockerized deployment

---

## 🏗️ Architecture

Video → YOLOv8 → Tracking → Event Engine → FastAPI → Streamlit Dashboard

---

## 🚀 How to Run

### Using Docker
```bash
docker-compose up --build

# Store Intelligence System

AI-powered retail analytics system using YOLOv8.

Features:
- Multi-camera analytics
- Person tracking
- Queue detection
- Zone analytics
- Heatmap analytics
- FastAPI backend
- Docker deployment

Tech Stack:
- Python
- YOLOv8
- OpenCV
- FastAPI
- Docker