# YOLOv8 Real-Time Object Detection API and Web App

This project provides a containerized real-time object detection service using the state-of-the-art YOLOv8 model. It consists of a FastAPI backend to serve model predictions and a Streamlit frontend to provide a user-friendly interface for image upload and detection.

## Project Structure

```text
/
├── api/                        # FastAPI application code
│   ├── main.py
│   ├── Dockerfile
│   └── requirements.txt
├── ui/                         # Streamlit application code
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── models/                     # Directory for the YOLOv8 model
├── scripts/                    # Helper scripts
│   └── download_model.sh       # Script to download the YOLOv8n model
├── output/                     # Directory for saving annotated images
├── .env.example                # Template for environment variables
├── docker-compose.yml          # Docker Compose configuration
└── README.md                   # Project documentation
```

## Setup and Installation

### Prerequisites
- Docker
- Docker Compose
- Git

### 1. Clone the repository
```bash
git clone <repository_url>
cd <repository_directory>
```

### 2. Configure Environment Variables
Copy the `.env.example` file to create a `.env` file:
```bash
cp .env.example .env
```
The `.env` file contains the default environment variables for ports and model paths. You can modify these if needed.

### 3. Build and Run the Services
Use Docker Compose to build and start the containers. The containers will automatically download the required YOLOv8n model during the build process of the API container.
```bash
docker-compose up --build -d
```

### 4. Verify Services
Check the status of the containers:
```bash
docker-compose ps
```
Ensure that the `api` service is reported as `healthy`.

## Usage

### Web UI
Access the Streamlit web interface by navigating to `http://localhost:8501` (or your configured `UI_PORT`) in your web browser. You can upload images (JPG, JPEG, PNG), adjust the confidence threshold, and view the detected objects along with bounding boxes.

### API Endpoints

The API service runs on `http://localhost:8000` (or your configured `API_PORT`).

#### `GET /health`
Returns the health status of the API service.
**Response (200 OK):**
```json
{
  "status": "ok"
}
```

#### `POST /detect`
Accepts an image and an optional confidence threshold, and returns the bounding boxes, scores, labels, and a summary.
**Parameters:**
- `image`: An image file (multipart/form-data).
- `confidence_threshold` (optional): Float value to filter predictions by confidence. Default is `0.25`.

**Response (200 OK):**
```json
{
  "detections": [
    {
      "box": [150.0, 200.0, 250.0, 400.0],
      "label": "person",
      "score": 0.92
    }
  ],
  "summary": {
    "person": 1
  }
}
```
The API will also save an annotated version of the image to the `output` directory, which is shared via Docker volumes.

## Troubleshooting
- If the `api` container fails its health check, view the logs: `docker-compose logs api`.
- Ensure the `.env` file exists and the values match the configuration in `docker-compose.yml`.
- The `.pt` model files and `.env` files are excluded from version control for security and repository size reasons.
