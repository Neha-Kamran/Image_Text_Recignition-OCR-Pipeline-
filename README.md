# Image Text Recognition (OCR) Pipeline

## Overview

The **Image Text Recognition (OCR) Pipeline** is a Python-based computer vision project that extracts text from images such as receipts, invoices, and scanned documents. It uses OpenCV for image pre-processing and the Tesseract OCR engine for optical character recognition (OCR), producing cleaner and more accurate text extraction.

---

## Features

- Image pre-processing using grayscale conversion.
- Noise reduction with Gaussian Blur.
- Image binarization using Otsu's Thresholding.
- OCR text extraction using Tesseract.
- Configured for sparse text layouts such as receipts and invoices.
- Filters low-confidence OCR results to improve output quality.
- Displays extracted text along with an overall confidence score.

---

## Technologies Used

- Python
- OpenCV (`cv2`)
- PyTesseract
- Pillow (`PIL`)
- Tesseract OCR Engine

---

## Concepts Implemented

- Optical Character Recognition (OCR)
- Image Pre-processing
- Grayscale Conversion
- Gaussian Blur
- Otsu's Thresholding
- Sparse Text Layout Recognition
- Confidence-Based Text Filtering
- Computer Vision

---

## Project Workflow

1. Load the input image.
2. Convert the image to grayscale.
3. Apply Gaussian Blur to reduce image noise.
4. Perform Otsu's Thresholding to enhance text visibility.
5. Extract text using the Tesseract OCR engine.
6. Remove low-confidence detections.
7. Display the cleaned text along with the OCR confidence score.

---

## Prerequisites

Before running the project, ensure you have:

- Python 3.12 or later
- Tesseract OCR Engine installed and added to your system PATH

---

## Installation

Install the required Python libraries:

```bash
pip install opencv-python pillow pytesseract
```

---

## Project Structure

```text
Image_Text_Recognition/
│
├── ocr_project.py
├── sample_text.png
├── README.md
├── requirements.txt
└── .gitignore
```

---

## How to Run

1. Clone the repository or download the project.

2. Navigate to the project folder.

```bash
cd "C:\Users\Admin\Desktop\Image_Text_Recognition"
```

3. Ensure your input image is named:

```text
sample_text.png
```

and is placed inside the project directory.

4. Run the script:

```bash
python ocr_project.py
```

If Python is not added to your PATH, use your full Python executable path:

```bash
C:\Users\Admin\AppData\Local\Programs\Python\Python312\python.exe ocr_project.py
```
---
