# DOAN_CROPDISEASE

Project phát hiện bệnh cây trồng sử dụng CNN với TensorFlow, có GUI để train và dự đoán.

---

## 1️⃣ Yêu cầu

- Python 3.10+  
- TensorFlow 2.13+  
- VS Code (khuyến nghị)  
- GPU (tuỳ chọn, nếu muốn train nhanh)

---

## 2️⃣ Cấu trúc project

DOAN_CropDisease/
│
├─ dataset/ # Chứa ảnh cây trồng (train/val/TEST)
│   ├─ train/
│   │   ├─ Tomato_Healthy/
│   │   ├─ Tomato_LateBlight/
│   │   ├─ Tomato_LeafSpot/
│   │   └─ Not_Tomato/  # Class mới: không phải cà chua
│   ├─ val/
│   └─ TEST/
├─ logs/ # Lưu log train và model
├─ src/
│ ├─ core/
│ │ ├─ train.py # Hàm train model CNN (PyTorch)
│ │ ├─ preprocessing.py # Preprocessing và augmentation
│ │ └─ data_utils.py # Helper load/augment data
│ ├─ models/
│ │ └─ resnet_model.py # Model ResNet18
│ ├─ gui/
│ │ ├─ train_gui.py # GUI Tkinter để train model
│ │ └─ predict_gui.py # GUI Tkinter để predict
│ ├─ utils/
│ │ ├─ logger.py # Ghi log train
│ │ └─ utils.py # Hàm tiện ích chung
│ ├─ predict/
│ │ └─ predict.py # Script test ảnh mới
│ └─ rules/
│     └─ disease_rules.py # Luật phát hiện bệnh
├─ add_not_tomato_images.py # Script thêm ảnh class Not_Tomato
├─ requirements_torch.txt # Dependencies PyTorch
├─ .gitignore
└─ README.txt

yaml
Sao chép mã

---

## 3️⃣ Setup môi trường

### 3.1 Tạo virtual environment
Mở terminal tại gốc project:
```bash
python -m venv tf_env
3.2 Kích hoạt environment
Windows PowerShell:

powershell
Sao chép mã
D:\DOAN_CropDisease\tf_env\Scripts\Activate.ps1
Windows CMD:

cmd
Sao chép mã
D:\DOAN_CropDisease\tf_env\Scripts\activate.bat
Kiểm tra Python:

powershell
Sao chép mã
python --version
3.3 Cài đặt TensorFlow
powershell
Sao chép mã
pip install --upgrade pip
pip install tensorflow
Nếu muốn sử dụng GPU, đảm bảo driver CUDA và cuDNN đúng version tương thích với TensorFlow.

4️⃣ Chuẩn bị Dataset
Tạo folder Dataset/ với cấu trúc:

bash
Sao chép mã
Dataset/
├─ train/
│   ├─ class1/
│   ├─ class2/
│   └─ ...
└─ test/
    ├─ class1/
    ├─ class2/
    └─ ...
Mỗi class chứa ảnh tương ứng của bệnh/cây.

5️⃣ Train Model
5.1 Dùng GUI
Mở VS Code → terminal đã activate tf_env

Chạy GUI:

powershell
Sao chép mã
python src/gui/train_gui.py
Nhấn "Bắt đầu Train" → sau khi train xong, accuracy và đường dẫn model sẽ hiển thị.

5.2 Dùng script core
python
Sao chép mã
from src.core.train_model import train_model
acc, path = train_model(dataset_dir="Dataset", save_dir="saved_model", epochs=10)
print(f"Train xong! Accuracy: {acc:.4f}, model lưu tại: {path}")
6️⃣ Predict ảnh mới
6.1 Dùng script
powershell
Sao chép mã
python src/predict/predict.py
Script sẽ load model trong saved_model/crop_model và dự đoán ảnh mới.

6.2 Dùng core function
python
Sao chép mã
from src.core.predict import predict_image_core
idx, conf = predict_image_core("Dataset/test_leaf.jpg")
print(f"Dự đoán class: {idx}, confidence: {conf:.4f}")
7️⃣ Ghi log kết quả
Kết quả train được ghi tự động vào logs/train_log.txt bằng logger.py

python
Sao chép mã
from src.utils.logger import log_train_result
log_train_result(accuracy=0.95)
8️⃣ Lưu ý
Không commit folder Dataset/, logs/, saved_model/, tf_env/ vào Git.

Có thể tăng số epoch trong train_model.py hoặc GUI nếu muốn train lâu hơn.

Nếu dataset lớn, nên sử dụng GPU để train nhanh.

r
Sao chép mã

---

Mình đã viết **README.md đầy đủ hướng dẫn setup từ đầu**, kèm chi tiết về **cấu trúc project, virtual env, train, predict, log**.  

Nếu bạn muốn, mình có thể **viết luôn toàn bộ code `train_model.py` + `train_gui.py` + `logger.py` + `utils.py` + `predict.py` hoàn chỉnh**, đầy đủ để chỉ cần copy vào folder là chạy được.  

Bạn có muốn mình làm luôn không?