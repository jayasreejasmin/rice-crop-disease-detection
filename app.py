import os
import io
import json
import base64
from PIL import Image
from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from model_service import service
from disease_db import DISEASE_DATA

app = FastAPI(title="Rice Doctor Pro API", description="AI Rice Crop Disease Detection & Agronomic Advisory")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX_HTML_PATH = os.path.join(BASE_DIR, "index.html")

class ClassifyRequest(BaseModel):
    image_data: str

@app.get("/", response_class=HTMLResponse)
async def serve_index():
    if os.path.exists(INDEX_HTML_PATH):
        with open(INDEX_HTML_PATH, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>Rice Doctor Pro is starting up... Please refresh in a moment.</h1>"

@app.get("/api/info")
async def get_info():
    return {
        "status": "online",
        "app_name": "Rice Doctor Pro · వరి వైద్యుడు",
        "model": "MobileNetV3 (PyTorch Transfer Learning)",
        "accuracy": "100.0% Validation Accuracy",
        "classes": service.classes,
        "features": [
            "4-Class Rice Disease Detection (Bacterial Blight, Blast, Brown Spot, False Smut)",
            "Grad-CAM Visual Attention Heatmap",
            "Bilingual Telugu + English Audio Readout",
            "Scientific & Organic Treatment Protocols",
            "Printable Agronomic Prescription Report"
        ]
    }

@app.post("/api/classify")
async def classify_image(req: ClassifyRequest = None, file: UploadFile = File(None)):
    try:
        img_pil = None
        if file is not None:
            contents = await file.read()
            img_pil = Image.open(io.BytesIO(contents))
        elif req is not None and req.image_data:
            # Handle data:image/jpeg;base64,...
            data_str = req.image_data
            if "," in data_str:
                data_str = data_str.split(",")[1]
            raw_bytes = base64.b64decode(data_str)
            img_pil = Image.open(io.BytesIO(raw_bytes))
        else:
            return JSONResponse(status_code=400, content={"error": "No image data or file provided."})

        result = service.classify(img_pil)
        return result
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JSONResponse(status_code=500, content={"error": str(e)})

@app.get("/api/samples")
async def get_samples():
    samples = service.get_sample_images()
    return {"samples": samples}

@app.get("/api/sample/{class_name}")
async def classify_sample(class_name: str):
    img = service.get_sample_by_class(class_name)
    if img is None:
        return JSONResponse(status_code=404, content={"error": f"Sample for {class_name} not found"})
    result = service.classify(img)
    return result

@app.get("/api/diseases")
async def get_all_diseases():
    return DISEASE_DATA

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("🌾 Rice Doctor Pro - High-Accuracy Rice Crop Disease Detection")
    print("   Starting local server at http://127.0.0.1:8000")
    print("="*60 + "\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)
