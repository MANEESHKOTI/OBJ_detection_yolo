#!/bin/bash
# Create the models directory if it doesn't exist
mkdir -p models

# URL of the YOLOv8n model
MODEL_URL="https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt"

# Download the model using wget or curl
if ! [ -f "models/yolov8n.pt" ]; then
    echo "Downloading YOLOv8n model..."
    wget -qO models/yolov8n.pt $MODEL_URL || curl -sL -o models/yolov8n.pt $MODEL_URL
    echo "Model downloaded successfully to models/yolov8n.pt"
else
    echo "Model models/yolov8n.pt already exists."
fi
