# src/predict/predict.py
import sys

sys.stdout.reconfigure(encoding="utf-8")
import os
import torch
from torchvision import transforms
from PIL import Image
import json

# ==== Thêm src vào sys.path để import models ====
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.resnet_model import get_resnet18

# ==== Cấu hình ====
PROJECT_DIR = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
SRC_DIR = os.path.join(PROJECT_DIR, "src")
TEST_DIR = os.path.join(PROJECT_DIR, "dataset", "TEST")

LOGS_DIR = os.path.join(PROJECT_DIR, "logs")
MODEL_PATH = os.path.join(LOGS_DIR, "model_resnet.pth")
CLASS_MAPPING_PATH = os.path.join(LOGS_DIR, "class_mapping.json")
IMG_SIZE = 224
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ==== Load class mapping ====
with open(CLASS_MAPPING_PATH, "r") as f:
    class_to_idx = json.load(f)
idx_to_class = {v: k for k, v in class_to_idx.items()}

# ==== Load model ====
num_classes = len(class_to_idx)
model = get_resnet18(num_classes=num_classes, pretrained=False).to(DEVICE)
state_dict = torch.load(MODEL_PATH, map_location=DEVICE, weights_only=True)
model.load_state_dict(state_dict)
model.eval()

# ==== Transform ====
transform = transforms.Compose(
    [transforms.Resize((IMG_SIZE, IMG_SIZE)), transforms.ToTensor()]
)

# ==== Dự đoán ảnh trong folder test ====
if not os.path.exists(TEST_DIR):
    print(f" Không tìm thấy thư mục test: {TEST_DIR}")
else:
    for filename in os.listdir(TEST_DIR):
        file_path = os.path.join(TEST_DIR, filename)
        if os.path.isfile(file_path) and filename.lower().endswith(
            (".png", ".jpg", ".jpeg")
        ):
            image = Image.open(file_path).convert("RGB")
            img_tensor = transform(image).unsqueeze(0).to(DEVICE)

            with torch.no_grad():
                output = model(img_tensor)
                _, predicted = torch.max(output, 1)
                label = idx_to_class[predicted.item()]

            print(f"Ảnh: {filename} -> Dự đoán: {label}")
