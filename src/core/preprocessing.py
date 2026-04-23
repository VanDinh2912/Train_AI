import os
import cv2
import numpy as np
from torchvision import transforms
from PIL import Image

def preprocess_image(image_path, size=(224,224)):
    """Load và chuẩn hóa ảnh"""
    img = Image.open(image_path).convert('RGB')
    img = img.resize(size)
    img_array = np.array(img)/255.0  # normalize
    return img_array

def augment_image(image_path, save_path=None):
    """Tăng cường ảnh cơ bản: xoay, lật"""
    img = Image.open(image_path).convert('RGB')
    
    transform_list = transforms.Compose([
        transforms.RandomHorizontalFlip(),
        transforms.RandomVerticalFlip(),
        transforms.RandomRotation(20)
    ])
    
    img_aug = transform_list(img)
    
    if save_path:
        img_aug.save(save_path)
    return img_aug

def preprocess_dataset(dataset_dir, save_dir=None):
    """
    Tiền xử lý toàn bộ dataset
    Nếu save_dir được cung cấp, lưu ảnh đã xử lý
    """
    for class_name in os.listdir(dataset_dir):
        class_path = os.path.join(dataset_dir, class_name)
        if not os.path.isdir(class_path):
            continue
        
        target_dir = os.path.join(save_dir, class_name) if save_dir else None
        if target_dir and not os.path.exists(target_dir):
            os.makedirs(target_dir)
        
        for img_file in os.listdir(class_path):
            img_path = os.path.join(class_path, img_file)
            img_processed = preprocess_image(img_path)
            
            if target_dir:
                save_path = os.path.join(target_dir, img_file)
                Image.fromarray((img_processed*255).astype(np.uint8)).save(save_path)
