from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
from PIL import Image
from ultralytics import YOLO
import io
import os

app = FastAPI(title="YOLOv8 Object Detection API")

# Load the YOLOv8 model on startup
model_path = os.environ.get("MODEL_PATH", "/app/models/yolov8n.pt")
try:
    model = YOLO(model_path)
except Exception as e:
    print(f"Error loading model from {model_path}: {e}")
    model = None

@app.get("/health")
def health_check():
    if model is None:
        return JSONResponse(status_code=503, content={"status": "error", "message": "Model not loaded"})
    return {"status": "ok"}

@app.post("/detect")
async def detect_objects(image: UploadFile = File(...), confidence_threshold: float = Form(None)):
    if confidence_threshold is None:
        confidence_threshold = float(os.environ.get("CONFIDENCE_THRESHOLD_DEFAULT", "0.25"))

    try:
        # Read the uploaded image
        image_bytes = await image.read()
        try:
            img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid image file")

        # Perform inference
        results = model(img, conf=confidence_threshold)

        detections = []
        summary = {}

        # Process results
        for result in results:
            for box in result.boxes:
                # get bounding box coordinates [x_min, y_min, x_max, y_max]
                b = box.xyxy[0].tolist()
                score = float(box.conf[0])
                label_id = int(box.cls[0])
                label_name = model.names[label_id]

                detections.append({
                    "box": b,
                    "label": label_name,
                    "score": score
                })
                
                # update summary
                summary[label_name] = summary.get(label_name, 0) + 1
            
            # Save annotated image
            output_dir = "/app/output"
            os.makedirs(output_dir, exist_ok=True)
            output_file = os.path.join(output_dir, "last_annotated.jpg")
            result.save(filename=output_file)

        return {"detections": detections, "summary": summary}

    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
