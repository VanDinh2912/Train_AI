import os

VAL_PATH = r"C:/ANH_PYTHON/val"  # folder gốc val
for class_folder in os.listdir(VAL_PATH):
    class_path = os.path.join(VAL_PATH, class_folder)
    if os.path.isdir(class_path):
        imgs = [
            f
            for f in os.listdir(class_path)
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ]
        print(class_folder, ":", len(imgs), "ảnh hợp lệ")
