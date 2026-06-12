FROM python:3.9-slim

WORKDIR /app

# Install system dependencies including wget for downloading the model
RUN apt-get update && apt-get install -y \
    wget \
    curl \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Execute a similar command to the download_model.sh script to ensure model is present
RUN mkdir -p /app/models && \
    wget -qO /app/models/yolov8n.pt https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt

COPY . .

# Expose port
EXPOSE 8000

# Start FastAPI application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
