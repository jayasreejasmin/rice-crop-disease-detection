from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_all():
    r_info = client.get('/api/info')
    print("API Info:", r_info.status_code, r_info.json()["model"])

    r_samples = client.get('/api/samples')
    samples = r_samples.json()["samples"]
    print(f"Loaded {len(samples)} samples:")
    for s in samples:
        print(" -", s["class_name"])

    classes = [
        "Bacterial Blight Disease",
        "Blast Disease",
        "Brown Spot Disease",
        "False Smut Disease"
    ]

    print("\nTesting classification for all 4 classes:")
    for c in classes:
        resp = client.get(f"/api/sample/{c}")
        data = resp.json()
        pred = data["predicted_class"]
        conf = data["confidence_percent"]
        heatmap = bool(data["heatmap_url"])
        print(f"Class: {c:25} => Detected: {pred:25} | Confidence: {conf}% | Heatmap: {heatmap}")

if __name__ == "__main__":
    test_all()
