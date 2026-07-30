# 🛒 Store Intelligence System

> AI-powered retail analytics system using **YOLOv8**, **ByteTrack**, **FastAPI**, **Docker**, and **SQLite** for real-time customer tracking, occupancy monitoring, and business intelligence.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-red)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-green)
![Docker](https://img.shields.io/badge/Docker-Container-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📌 Overview

The **Store Intelligence System** is an AI-powered retail analytics platform that uses computer vision to monitor customer movement inside a retail store. It detects and tracks customers in real time, providing valuable business insights such as occupancy, customer flow, and store activity.

The project combines modern AI models with a scalable backend to help retailers make data-driven decisions.

---

## ✨ Features

- 🎯 Real-time customer detection using YOLOv8
- 👥 Multi-object tracking with ByteTrack
- 📊 Store occupancy monitoring
- 📈 Customer analytics dashboard
- ⚡ FastAPI backend
- 🗄 SQLite database integration
- 🐳 Docker support
- 📹 Video stream processing
- 📦 Modular and scalable architecture

---

## 🛠 Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python 3.12 |
| AI Model | YOLOv8 |
| Tracking | ByteTrack |
| Backend | FastAPI |
| Database | SQLite |
| Containerization | Docker |
| Computer Vision | OpenCV |
| Deep Learning | PyTorch |

---

## 📂 Project Structure

```
store-intelligence-system/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── tracker.py
├── database/
├── models/
├── templates/
├── static/
├── screenshots/
└── README.md
```
# 📐 System Design

## 🏗️ System Architecture

![Architecture](docs/architecture.png)

---

## 🔄 Workflow

![Workflow](docs/workflow.png)

---

## 🐳 Docker Architecture

![Docker](docs/Docker_Architecture_Diagram.png)

---

## 🗄 Database ER Diagram

![ER Diagram](docs/Database_ER_Diagram.png)

---

## ☁ Deployment Architecture

![Deployment](docs/Deployment_Architecture.png)

---

## 🔀 Data Flow Diagram

![DFD](docs/dataflow.png)
---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/RAM-Shinde1980/store-intelligence-system.git
cd store-intelligence-system
```

### Create Virtual Environment

```bash
py -3.12 -m venv venv
```

### Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Run the Project

```bash
python app.py
```

---

## 🐳 Run with Docker

Build and start the project:

```bash
docker compose up --build
```

Stop the containers:

```bash
docker compose down
```

---

## 📊 Future Enhancements

- Customer heatmap visualization
- Sales prediction dashboard
- Queue management
- Face recognition (optional)
- Cloud deployment (AWS/Azure)
- Power BI integration
- Mobile dashboard

---

## 🎯 Applications

- Retail Analytics
- Shopping Malls
- Supermarkets
- Smart Stores
- Customer Behaviour Analysis
- Occupancy Monitoring

---

## 📸 Screenshots

> Add screenshots here.

Example:

```
screenshots/
│
├── dashboard.png
├── detection.png
├── analytics.png
├── docker.png
```

---

## 👨‍💻 Author

**Ramji Vinayak Shinde**

- LinkedIn: https://www.linkedin.com/in/ramji-shinde-a3b52a220
- GitHub: https://github.com/RAM-Shinde1980

---

## ⭐ If you found this project useful, please consider giving it a Star.
