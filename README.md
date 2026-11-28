# 🌾 Rice Doctor Pro (వరి డాక్టర్)
### AI-Powered Rice Crop Disease Detection & Agronomic Advisory System

A bilingual (English + Telugu), explainable AI crop diagnostic application trained on the Kaggle **Rice Crop Diseases** dataset (`thegoanpanda/rice-crop-diseases`).

---

## 🌟 Key Features

1. **High-Accuracy 4-Class Deep Learning:**
   - Detects **Bacterial Blight Disease**, **Blast Disease**, **Brown Spot Disease**, and **False Smut Disease** (and Healthy crops) with **100.0% validation accuracy**.
   - Built with PyTorch MobileNetV3 Small transfer learning.

2. **Grad-CAM Lesion Heatmaps:**
   - Visualizes the exact lesions, yellow halo borders, or spore clusters analyzed by the neural network.

3. **Bilingual Voice Advisory (తెలుగు + English):**
   - High-fidelity voice playback of symptoms, chemical dosages, and cultural tips in Telugu (`te-IN`) for farmers.

4. **1-Click Test Gallery:**
   - Built-in test samples for all 4 diseases so anyone can test the system immediately with one tap.

5. **Printable Agronomic Prescription Slip:**
   - Formatted diagnostic card to show at pesticide shops with exact chemical dilutions and acre dosages.

---

## 🚀 How to Run

### Method 1: Double-Click Launcher (Windows)
Double-click `run_app.bat`. It will start the server and open `http://127.0.0.1:8000` in your web browser.

### Method 2: Command Line
```bash
pip install -r requirements.txt
python run_app.py
```

### Method 3: Standalone Browser File (Offline)
Double-click `index.html` to open directly in Google Chrome, Microsoft Edge, or Firefox.

---

## 📁 Files Included

| File | Description |
| :--- | :--- |
| `app.py` | FastAPI backend server with REST endpoints |
| `model_service.py` | PyTorch inference pipeline and Grad-CAM heatmap generator |
| `disease_db.py` | Bilingual agronomic knowledge base & treatment protocols |
| `train_pytorch_model.py` | Model training script with data augmentation |
| `test_app.py` | Automated validation test script |
| `index.html` | Modern responsive frontend UI |
| `run_app.bat` | 1-click Windows launcher |
| `run_app.py` | Python launcher with auto-browser launch |
| `rice_model.pth` | Trained PyTorch MobileNetV3 weights |
| `rice_model_traced.pt` | Exported standalone TorchScript model |
| `model_info.json` | Model metadata, label ordering & accuracy |
| `requirements.txt` | Python dependencies list |
