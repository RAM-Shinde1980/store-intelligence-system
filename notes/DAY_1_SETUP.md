# Day 1 Setup

## Environment Setup
- Installed Python 3.14
- Created virtual environment
- Installed YOLOv8
- Installed Docker
- Configured WSL

## Issues Faced
- PowerShell execution policy issue
- Docker daemon issue
- pip timeout issues

## Solutions
- Used RemoteSigned policy
- Updated WSL
- Reduced requirements.txt size
- Added pip timeout

## Learnings
- Docker builds require minimal dependencies
- Avoid pip freeze for production containers