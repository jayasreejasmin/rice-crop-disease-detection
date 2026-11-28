import os
import io
import json
import base64
import numpy as np
from PIL import Image
import torch
import torch.nn as nn
import torch.nn.functional as F
from torchvision import models, transforms

from disease_db import DISEASE_DATA

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "rice_model.pth")
INFO_PATH = os.path.join(BASE_DIR, "model_info.json")
CANDIDATE_DATA_DIRS = [
    r"C:\Users\Kalyani Punnana\Downloads\archive\Rice_Diseases",
    r"C:\Users\Kalyani Punnana\.cache\kagglehub\datasets\thegoanpanda\rice-crop-diseases\versions\1\Rice_Diseases",
    r"C:\Users\Kalyani Punnana\.cache\kagglehub\datasets\thegoanpanda\rice-crop-diseases\1.archive\Rice_Diseases",
    "./Rice_Diseases",
    "/kaggle/input/rice-crop-diseases/Rice_Diseases",
]
DATA_DIR = next((d for d in CANDIDATE_DATA_DIRS if os.path.exists(d)), CANDIDATE_DATA_DIRS[0])

class RiceDiseaseModelService:
    def __init__(self):
        self.device = torch.device("cpu")
        self.classes = [
            "Bacterial Blight Disease",
            "Blast Disease",
            "Brown Spot Disease",
            "False Smut Disease"
        ]
        self.model = None
        self.activations = None
        self.gradients = None
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ])
        self.load_model()

    def _forward_hook(self, module, inp, out):
        self.activations = out

    def _backward_hook(self, module, grad_in, grad_out):
        self.gradients = grad_out[0]

    def load_model(self):
        if not os.path.exists(MODEL_PATH):
            print(f"Warning: {MODEL_PATH} not found. Model will initialize with default weights.")
            return

        with open(INFO_PATH, "r") as f:
            info = json.load(f)
            self.classes = info.get("classes", self.classes)

        model = models.mobilenet_v3_small()
        in_features = model.classifier[3].in_features
        model.classifier[3] = nn.Sequential(
            nn.Dropout(p=0.3),
            nn.Linear(in_features, len(self.classes))
        )

        state_dict = torch.load(MODEL_PATH, map_location=self.device, weights_only=True)
        model.load_state_dict(state_dict)
        model.to(self.device)
        model.eval()

        # Register Grad-CAM hooks on the final convolutional layer
        target_layer = model.features[12]
        target_layer.register_forward_hook(self._forward_hook)
        target_layer.register_full_backward_hook(self._backward_hook)

        self.model = model
        print("Rice Disease MobileNetV3 Model loaded and ready with Grad-CAM hooks!")

    def generate_heatmap(self, img_pil, pred_idx):
        if self.activations is None or self.gradients is None:
            return None

        # Compute weights from gradients: average pooling
        weights = torch.mean(self.gradients, dim=(2, 3), keepdim=True)
        cam = torch.sum(weights * self.activations, dim=1, keepdim=True)
        cam = F.relu(cam)

        cam_np = cam.squeeze().detach().cpu().numpy()
        cam_min, cam_max = np.min(cam_np), np.max(cam_np)
        if cam_max > cam_min:
            cam_norm = (cam_np - cam_min) / (cam_max - cam_min)
        else:
            cam_norm = np.zeros_like(cam_np)

        # Upscale CAM to original image size
        cam_img = Image.fromarray((cam_norm * 255).astype(np.uint8)).resize(img_pil.size, Image.Resampling.BILINEAR)
        cam_arr = np.array(cam_img) / 255.0

        # Create JET colormap (blue to cyan to yellow to red)
        # Red: high attention, Blue: background/low attention
        r = np.clip(1.5 - np.abs(cam_arr * 4 - 3), 0, 1)
        g = np.clip(1.5 - np.abs(cam_arr * 4 - 2), 0, 1)
        b = np.clip(1.5 - np.abs(cam_arr * 4 - 1), 0, 1)
        heatmap = np.stack([r, g, b], axis=-1) * 255.0

        orig_arr = np.array(img_pil.convert("RGB")).astype(np.float32)
        # Blend original with heatmap: 65% original + 35% heatmap
        overlay = (orig_arr * 0.6 + heatmap * 0.4).clip(0, 255).astype(np.uint8)
        overlay_pil = Image.fromarray(overlay)

        buf = io.BytesIO()
        overlay_pil.save(buf, format="JPEG", quality=88)
        b64 = base64.b64encode(buf.getvalue()).decode("utf-8")
        return f"data:image/jpeg;base64,{b64}"

    def classify(self, img_pil):
        if self.model is None:
            self.load_model()

        img_rgb = img_pil.convert("RGB")
        tensor = self.transform(img_rgb).unsqueeze(0).to(self.device)
        tensor.requires_grad = True

        out = self.model(tensor)
        probs = torch.softmax(out, dim=1)[0]

        pred_idx = torch.argmax(probs).item()
        confidence = probs[pred_idx].item()
        predicted_class = self.classes[pred_idx]

        # Backward pass for Grad-CAM
        self.model.zero_grad()
        out[0, pred_idx].backward()

        heatmap_b64 = self.generate_heatmap(img_rgb, pred_idx)

        # Build full probabilities dict for all 4 classes
        prob_dict = {}
        for idx, c in enumerate(self.classes):
            prob_dict[c] = round(probs[idx].item(), 4)

        # Get agronomic disease metadata
        advisory = DISEASE_DATA.get(predicted_class, DISEASE_DATA["Brown Spot Disease"])

        # Convert input image to thumbnail base64 for display
        thumb = img_rgb.copy()
        thumb.thumbnail((600, 600))
        buf = io.BytesIO()
        thumb.save(buf, format="JPEG", quality=85)
        orig_b64 = f"data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode('utf-8')}"

        return {
            "predicted_class": predicted_class,
            "confidence": round(confidence, 4),
            "confidence_percent": round(confidence * 100, 1),
            "all_probabilities": prob_dict,
            "advisory": advisory,
            "heatmap_url": heatmap_b64,
            "image_url": orig_b64,
            "engine": "PyTorch MobileNetV3 (Deep Learning)"
        }

    def get_sample_images(self):
        samples = []
        if not os.path.exists(DATA_DIR):
            return samples

        for c in self.classes:
            c_dir = os.path.join(DATA_DIR, c)
            if not os.path.exists(c_dir):
                continue
            files = [f for f in os.listdir(c_dir) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
            if files:
                # pick a representative image
                sample_file = files[0]
                filepath = os.path.join(c_dir, sample_file)
                try:
                    img = Image.open(filepath).convert("RGB")
                    img.thumbnail((200, 200))
                    buf = io.BytesIO()
                    img.save(buf, format="JPEG", quality=80)
                    b64 = base64.b64encode(buf.getvalue()).decode("utf-8")
                    adv = DISEASE_DATA.get(c, {})
                    samples.append({
                        "class_name": c,
                        "name_en": adv.get("name_en", c),
                        "name_te": adv.get("name_te", c),
                        "filename": sample_file,
                        "thumbnail": f"data:image/jpeg;base64,{b64}"
                    })
                except Exception as e:
                    print(f"Error loading sample for {c}: {e}")
        return samples

    def get_sample_by_class(self, class_name):
        if not os.path.exists(DATA_DIR):
            return None
        c_dir = os.path.join(DATA_DIR, class_name)
        if not os.path.exists(c_dir):
            return None
        files = [f for f in os.listdir(c_dir) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
        if not files:
            return None
        filepath = os.path.join(c_dir, files[0])
        img = Image.open(filepath).convert("RGB")
        return img

# Global singleton service
service = RiceDiseaseModelService()
