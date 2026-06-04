FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --timeout 1000 numpy==1.26.4

RUN pip install --no-cache-dir --timeout 1000 ultralytics opencv-python-headless fastapi uvicorn pandas

COPY . .

CMD ["python", "pipeline/run_pipeline.py"]