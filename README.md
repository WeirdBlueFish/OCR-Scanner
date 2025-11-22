# 📄 Smart Document Scanner (OCR)

This project is an **Optical Character Recognition (OCR)** tool designed to digitize physical documents, invoices, and labels. It utilizes **Tesseract 4** engine combined with **OpenCV** image preprocessing to accurately extract text from noisy or low-light images.

## ✨ Features
* **Image Preprocessing:** Uses OpenCV (Grayscale & Thresholding) to clean images before processing.
* **High Accuracy:** Leverages Google's Tesseract engine for robust text recognition.
* **Digit Mode:** Optimized configuration for extracting numerical data (e.g., Invoice IDs, Serial Numbers).
* **Automated Export:** Saves extracted text directly to structured text files.

## 🛠️ Tech Stack
* Python 3.x
* Tesseract OCR Engine
* OpenCV (Computer Vision)
* Pillow (PIL)

## 🚀 How to Run

1. **Install Tesseract Engine:**
   - macOS: `brew install tesseract`
   - Windows: Download installer from UB-Mannheim.

2. **Install Python Dependencies:**
   ```bash
   pip install -r requirements.txt```

3. **Run the Scanner:**

```Bash
python ocr_advanced.py```

Developed by Farbod Mehrgan