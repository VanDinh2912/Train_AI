"""
Script helper để thêm ảnh vào class Not_Tomato
Sử dụng: python add_not_tomato_images.py
"""
import os
import shutil
from tkinter import filedialog, Tk
import sys

sys.stdout.reconfigure(encoding="utf-8")

def add_images_to_not_tomato():
    root = Tk()
    root.withdraw()  # Ẩn cửa sổ main

    print("=== Thêm ảnh vào class Not_Tomato ===")
    print("Chọn các ảnh không phải cây cà chua (lá cây khác, đồ vật, v.v.)")

    # Chọn ảnh
    file_paths = filedialog.askopenfilenames(
        title="Chọn ảnh không phải cà chua",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
    )

    if not file_paths:
        print("Không có ảnh nào được chọn.")
        return

    # Chọn train hoặc val
    print("\nChọn nơi lưu ảnh:")
    print("1. dataset/train/Not_Tomato")
    print("2. dataset/val/Not_Tomato")

    choice = input("Nhập lựa chọn (1 hoặc 2): ").strip()

    if choice == "1":
        target_dir = "dataset/train/Not_Tomato"
    elif choice == "2":
        target_dir = "dataset/val/Not_Tomato"
    else:
        print("Lựa chọn không hợp lệ. Mặc định lưu vào train.")
        target_dir = "dataset/train/Not_Tomato"

    os.makedirs(target_dir, exist_ok=True)

    # Copy ảnh
    copied = 0
    for file_path in file_paths:
        filename = os.path.basename(file_path)
        dest_path = os.path.join(target_dir, filename)

        # Tránh trùng tên
        counter = 1
        while os.path.exists(dest_path):
            name, ext = os.path.splitext(filename)
            dest_path = os.path.join(target_dir, f"{name}_{counter}{ext}")
            counter += 1

        shutil.copy2(file_path, dest_path)
        copied += 1
        print(f"Đã copy: {filename} -> {dest_path}")

    print(f"\n✓ Đã thêm {copied} ảnh vào {target_dir}")

if __name__ == "__main__":
    add_images_to_not_tomato()
