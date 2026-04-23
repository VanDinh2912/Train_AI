import sys
import os

# Thêm thư mục src vào sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import torch
from torchvision import transforms
import json
import os
from models.resnet_model import get_resnet18

# ==== Đường dẫn ====
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Thay vì nằm trong src/logs, logs thực tế ở ngoài src
LOGS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "logs"
)


MODEL_PATH = os.path.join(LOGS_DIR, "model_resnet.pth")
CLASS_MAPPING_PATH = os.path.join(LOGS_DIR, "class_mapping.json")
IMG_SIZE = 224
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ==== Load class mapping ====
with open(CLASS_MAPPING_PATH, "r") as f:
    class_to_idx = json.load(f)
idx_to_class = {v: k for k, v in class_to_idx.items()}
# Ánh xạ tên class (từ dataset) sang tên bệnh tiếng Việt
# Ánh xạ tên class (từ dataset) sang tên bệnh tiếng Việt
class_name_vi = {
    "Tomato_Healthy": "Cà chua khỏe mạnh",
    "Tomato_LateBlight": "Bệnh cháy muộn cà chua",
    "Tomato_LeafSpot": "Bệnh đốm lá cà chua",
}


# ==== Load model ====
num_classes = len(class_to_idx)
model = get_resnet18(num_classes=num_classes, pretrained=False).to(DEVICE)
model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
model.eval()

# ==== Transform ====
transform = transforms.Compose(
    [transforms.Resize((IMG_SIZE, IMG_SIZE)), transforms.ToTensor()]
)


class PredictGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Crop Disease Prediction GUI")
        self.root.geometry("600x500")

        self.label = tk.Label(root, text="Chọn ảnh để dự đoán", font=("Arial", 14))
        self.label.pack(pady=10)

        self.img_label = tk.Label(root)
        self.img_label.pack()

        self.result_label = tk.Label(root, text="", font=("Arial", 16), fg="blue")
        self.result_label.pack(pady=10)

        self.btn = tk.Button(root, text="Chọn ảnh", command=self.load_image)
        self.btn.pack()

    def load_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png")]
        )
        if not file_path:
            return

        # Hiển thị ảnh
        pil_img = Image.open(file_path).convert("RGB")
        pil_img_resized = pil_img.resize((200, 200))
        img_tk = ImageTk.PhotoImage(pil_img_resized)
        self.img_label.config(image=img_tk)
        self.img_label.image = img_tk

        # Chuẩn bị tensor
        img_tensor = transform(pil_img).unsqueeze(0).to(DEVICE)

        # Dự đoán
        with torch.no_grad():
            output = model(img_tensor)
            _, predicted = torch.max(output, 1)
            label_en = idx_to_class[predicted.item()]
            label_vi = class_name_vi.get(label_en, label_en)
        self.result_label.config(text=f"Kết quả: {label_vi}")


if __name__ == "__main__":
    root = tk.Tk()
    app = PredictGUI(root)
    root.mainloop()
