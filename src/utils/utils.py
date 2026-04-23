import os
import cv2
import numpy as np
from matplotlib import pyplot as plt

def load_image(path, size=(224, 224)):
    """Load image và resize"""
    img = cv2.imread(path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, size)
    img = img / 255.0  # normalize
    return img

def plot_images(images, titles=None):
    """Hiển thị nhiều ảnh"""
    n = len(images)
    plt.figure(figsize=(15,5))
    for i in range(n):
        plt.subplot(1, n, i+1)
        plt.imshow(images[i])
        if titles:
            plt.title(titles[i])
        plt.axis('off')
    plt.show()
