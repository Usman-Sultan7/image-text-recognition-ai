# 🔎 Image Text Recognition (OCR) with OpenCV + Tesseract

Extracts printed text from an image: OpenCV loads the image and converts it to grayscale, then Tesseract OCR reads the text. Built as Project 4 of the DecodeLabs AI Engineering internship (2026).

## Requirements
- Python 3.10+
- **Tesseract OCR** installed on your computer. On Windows the script uses `C:\Program Files\Tesseract-OCR\tesseract.exe` by default; set the `TESSERACT_CMD` environment variable if yours is somewhere else.

```bash
pip install -r requirements.txt
python ocr_engine.py
```

The script reads `sample_text.png` from the same folder and prints the extracted text.

## Next steps
- Add thresholding and denoising before OCR.
- Accept an image path as a command-line argument.

## Author
**Usman Sultan** · [LinkedIn](https://www.linkedin.com/in/usman-sultan-b16a53356/) · [Portfolio](https://usman-sultan7.github.io/)
