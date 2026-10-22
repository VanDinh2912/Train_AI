# src/core/train.py
import sys

sys.stdout.reconfigure(encoding="utf-8")
import os
import torch
from torch.utils.data import DataLoader
from torchvision import datasets, transforms
import json
from datetime import datetime
import argparse

# ==== Thêm src vào path để import models ====
SRC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(SRC_DIR)
from models.resnet_model import get_resnet18

# ==== Tham số từ GUI ====
parser = argparse.ArgumentParser()
parser.add_argument(
    "--train_dir", type=str, default=None
)
parser.add_argument("--val_dir", type=str, default=None)
parser.add_argument("--epochs", type=int, default=15)
parser.add_argument("--batch_size", type=int, default=16)
args = parser.parse_args()

# Lấy đường dẫn project hiện tại
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATASET_PATH = args.train_dir if args.train_dir else os.path.join(PROJECT_DIR, "dataset", "train")
VAL_PATH = args.val_dir if args.val_dir else os.path.join(PROJECT_DIR, "dataset", "val")
EPOCHS = args.epochs
BATCH_SIZE = args.batch_size
LR = 0.001
IMG_SIZE = 224
LOGS_PATH = os.path.join(PROJECT_DIR, "logs")
SAVED_MODEL_PATH = os.path.join(LOGS_PATH, "model_resnet.pth")

os.makedirs(LOGS_PATH, exist_ok=True)

# ==== Transform ====
transform = transforms.Compose(
    [
        transforms.Resize((IMG_SIZE, IMG_SIZE)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15),
        transforms.ToTensor(),
    ]
)

# ==== Dataset & DataLoader ====
train_dataset = datasets.ImageFolder(DATASET_PATH, transform=transform)
train_loader = DataLoader(
    train_dataset, batch_size=BATCH_SIZE, shuffle=True, num_workers=0
)

if os.path.exists(VAL_PATH):
    val_dataset = datasets.ImageFolder(VAL_PATH, transform=transform)
    val_loader = DataLoader(val_dataset, batch_size=BATCH_SIZE, shuffle=False)
else:
    val_loader = None
    print("Val folder không tồn tại, bỏ qua validation.")

# ==== Thiết bị ====
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Training on device: {device}")

# ==== Model, Loss, Optimizer ====
model = get_resnet18(num_classes=len(train_dataset.classes), pretrained=True).to(device)
criterion = torch.nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=LR)

# ==== Lưu class mapping ====
with open(os.path.join(LOGS_PATH, "class_mapping.json"), "w") as f:
    json.dump(train_dataset.class_to_idx, f)

# ==== Training loop ====
for epoch in range(EPOCHS):
    model.train()
    total_loss = 0
    correct = 0
    total = 0

    for imgs, labels in train_loader:
        imgs, labels = imgs.to(device), labels.to(device)
        optimizer.zero_grad()
        outputs = model(imgs)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        total_loss += loss.item()
        _, predicted = torch.max(outputs.data, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()

    acc = correct / total
    avg_loss = total_loss / len(train_loader)
    print(f"Epoch {epoch+1}/{EPOCHS} - Loss: {avg_loss:.4f} - Acc: {acc:.4f}")

    # ==== Validation ====
    if val_loader:
        model.eval()
        val_loss = 0
        val_correct = 0
        val_total = 0
        with torch.no_grad():
            for imgs, labels in val_loader:
                imgs, labels = imgs.to(device), labels.to(device)
                outputs = model(imgs)
                loss = criterion(outputs, labels)
                val_loss += loss.item()
                _, predicted = torch.max(outputs.data, 1)
                val_total += labels.size(0)
                val_correct += (predicted == labels).sum().item()
        val_acc = val_correct / val_total
        val_avg_loss = val_loss / len(val_loader)
        print(f"Validation - Loss: {val_avg_loss:.4f} - Acc: {val_acc:.4f}")

# ==== Lưu model ====
torch.save(model.state_dict(), SAVED_MODEL_PATH)
print(f"Training finished, model saved at {SAVED_MODEL_PATH}")

# ==== Ghi log ====
log_file = os.path.join(LOGS_PATH, "train_log.txt")
with open(log_file, "a") as f:
    f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Train model ResNet18\n")
    f.write(f"Train Dataset: {DATASET_PATH}\n")
    f.write(f"Val Dataset: {VAL_PATH if val_loader else 'None'}\n")
    f.write(f"Epochs: {EPOCHS}\n")
    f.write(f"Train Accuracy: {acc:.4f}, Train Loss: {avg_loss:.4f}\n")
    if val_loader:
        f.write(f"Val Accuracy: {val_acc:.4f}, Val Loss: {val_avg_loss:.4f}\n")
    f.write(f"Model saved at: {SAVED_MODEL_PATH}\n")
    f.write("--------------------------------------------------\n")
