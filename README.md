# Computer Vision: Image Text Recognition (Project 4)

An Optical Character Recognition (OCR) pipeline built as part of the DecodeLabs AI Engineering training program to extract unstructured text from raw images.

## Technical Highlights
- **Image Ingestion & Preprocessing:** Utilizes `OpenCV` to load and convert images to grayscale, optimizing contrast for character recognition.
- **Text Extraction:** Implements `Tesseract OCR` to scan the preprocessed matrix and parse characters into readable string formats.
- **Environment Integration:** Seamlessly bridges Python wrappers with external C++ execution binaries.

## How to Run
Ensure Tesseract-OCR is installed on your system.
```bash
py ocr_engine.py
