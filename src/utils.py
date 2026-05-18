import cv2
import numpy as np

def load_image(path):
    img = cv2.imread(path, 0)
    return img

def normalize(img):
    return img / 255.0

def analyze_image(img):
    return {
        "mean": float(np.mean(img)),
        "std": float(np.std(img)),
        "min": int(np.min(img)),
        "max": int(np.max(img))
    }