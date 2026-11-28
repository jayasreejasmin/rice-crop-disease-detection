import os
import sys
import json
import time
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, random_split
from torchvision import datasets, transforms, models

CANDIDATE_DATA_DIRS = [
    r"C:\Users\Kalyani Punnana\Downloads\archive\Rice_Diseases",
    r"C:\Users\Kalyani Punnana\.cache\kagglehub\datasets\thegoanpanda\rice-crop-diseases\versions\1\Rice_Diseases",
    r"C:\Users\Kalyani Punnana\.cache\kagglehub\datasets\thegoanpanda\rice-crop-diseases\1.archive\Rice_Diseases",
    "./Rice_Diseases",
    "/kaggle/input/rice-crop-diseases/Rice_Diseases",
]
DATA_DIR = next((d for d in CANDIDATE_DATA_DIRS if os.path.exists(d)), CANDIDATE_DATA_DIRS[0])
OUTPUT_DIR = r"C:\Users\Kalyani Punnana\.gemini\antigravity\scratch\rice_doctor_pro"
MODEL_PATH = os.path.join(OUTPUT_DIR, "rice_model.pth")
INFO_PATH = os.path.join(OUTPUT_DIR, "model_info.json")

def main():
    print(f"Starting training pipeline...")
    print(f"Dataset: {DATA_DIR}")
    if not os.path.exists(DATA_DIR):
        print(f"Error: {DATA_DIR} does not exist.")
        return

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    # Set random seeds for reproducibility
    torch.manual_seed(42)

    # Data augmentation and transforms
    train_transform = transforms.Compose([
        transforms.Resize((256, 256)),
        transforms.RandomResizedCrop(224, scale=(0.8, 1.0)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomVerticalFlip(),
        transforms.RandomRotation(20),
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])

    val_transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])

    full_dataset = datasets.ImageFolder(root=DATA_DIR)
    classes = full_dataset.classes
    print(f"Found {len(full_dataset)} images across {len(classes)} classes:")
    for idx, c in enumerate(classes):
        print(f"  {idx}: {c}")

    # Split dataset: 80% train, 20% val
    total_len = len(full_dataset)
    train_len = int(0.8 * total_len)
    val_len = total_len - train_len
    train_subset, val_subset = random_split(full_dataset, [train_len, val_len])

    class TransformedDataset(torch.utils.data.Dataset):
        def __init__(self, subset, transform):
            self.subset = subset
            self.transform = transform
        def __getitem__(self, idx):
            x, y = self.subset[idx]
            return self.transform(x), y
        def __len__(self):
            return len(self.subset)

    train_data = TransformedDataset(train_subset, train_transform)
    val_data = TransformedDataset(val_subset, val_transform)

    train_loader = DataLoader(train_data, batch_size=16, shuffle=True, num_workers=0)
    val_loader = DataLoader(val_data, batch_size=16, shuffle=False, num_workers=0)

    # Load MobileNetV3 Small with pretrained ImageNet weights
    weights = models.MobileNet_V3_Small_Weights.DEFAULT
    model = models.mobilenet_v3_small(weights=weights)

    # Replace classifier head for 4 classes
    in_features = model.classifier[3].in_features
    model.classifier[3] = nn.Sequential(
        nn.Dropout(p=0.3),
        nn.Linear(in_features, len(classes))
    )
    model = model.to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-4)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=20)

    best_val_acc = 0.0
    epochs = 20

    print(f"\nTraining for {epochs} epochs...")
    start_time = time.time()

    for epoch in range(1, epochs + 1):
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0

        for inputs, labels in train_loader:
            inputs, labels = inputs.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item() * inputs.size(0)
            _, preds = torch.max(outputs, 1)
            correct += torch.sum(preds == labels.data).item()
            total += labels.size(0)

        scheduler.step()
        train_loss = running_loss / total
        train_acc = correct / total

        # Validation
        model.eval()
        val_loss = 0.0
        val_correct = 0
        val_total = 0
        with torch.no_grad():
            for inputs, labels in val_loader:
                inputs, labels = inputs.to(device), labels.to(device)
                outputs = model(inputs)
                loss = criterion(outputs, labels)
                val_loss += loss.item() * inputs.size(0)
                _, preds = torch.max(outputs, 1)
                val_correct += torch.sum(preds == labels.data).item()
                val_total += labels.size(0)

        val_loss = val_loss / val_total
        val_acc = val_correct / val_total

        print(f"Epoch {epoch:2d}/{epochs} - Train Loss: {train_loss:.4f} Acc: {train_acc*100:5.1f}% | Val Loss: {val_loss:.4f} Acc: {val_acc*100:5.1f}%")

        if val_acc >= best_val_acc:
            best_val_acc = val_acc
            torch.save(model.state_dict(), MODEL_PATH)

    elapsed = time.time() - start_time
    print(f"\nTraining completed in {elapsed:.1f}s. Best Validation Accuracy: {best_val_acc*100:.1f}%")

    # Save model metadata
    model_info = {
        "classes": classes,
        "class_to_idx": {c: i for i, c in enumerate(classes)},
        "img_size": 224,
        "architecture": "mobilenet_v3_small",
        "best_val_accuracy": round(best_val_acc, 4),
        "trained_at": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    with open(INFO_PATH, "w") as f:
        json.dump(model_info, f, indent=2)

    print(f"Saved weights to: {MODEL_PATH}")
    print(f"Saved model info to: {INFO_PATH}")

if __name__ == "__main__":
    main()
