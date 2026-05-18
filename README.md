# 🧠 Medical Imaging Mini Project

This project is a simple medical image processing pipeline built with Python. It loads, analyzes, normalizes, and visualizes medical images to learn the basics of medical imaging workflows.

---

## 📌 Project Overview

This project demonstrates a basic medical imaging workflow commonly used in bioinformatics and image analysis:

- Load medical images (PNG format)
- Compute basic statistics (mean, std, min, max)
- Normalize image intensity values
- Visualize images
- Compare multiple images
- Plot intensity histograms

---

## 📁 Project Structure

```text
miniproyecto/
│
├── data/
│   ├── sample_1.png
│   ├── sample_2.png
│   ├── sample_3.png
│
├── src/
│   └── utils.py
│
├── main.py
├── requirements.txt
└── README.md
```
---

## 🚀 How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the project

```bash
python main.py
```

---

## 🛠️ Technologies Used

- Python
- NumPy
- OpenCV
- Matplotlib

---

## 📊 What This Project Does

### Dataset analysis

Computes statistics for each image:
- Mean intensity
- Standard deviation
- Minimum and maximum values

### Visualization

- Displays medical images
- Compares multiple samples side by side
- Shows original vs normalized images

### Intensity analysis

- Histogram of pixel intensities

---

## 🧠 Educational Purpose

This project was created for learning purposes in medical image processing. It provides a foundation for more advanced topics such as:

- MRI analysis
- DICOM images
- Image segmentation
- Deep learning in medical imaging

---

## ✍️ Author

Biomedical / Bioinformatics student project
