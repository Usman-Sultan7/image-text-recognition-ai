import os
import cv2
import pytesseract

# Step 1: Link the Tesseract Executable (override with the TESSERACT_CMD environment variable)
pytesseract.pytesseract.tesseract_cmd = os.getenv(
    "TESSERACT_CMD", r'C:\Program Files\Tesseract-OCR\tesseract.exe'
)

image_path = 'sample_text.png'

# Step 2: Ingestion
image = cv2.imread(image_path)

if image is None:
    print(f"Error: Could not find '{image_path}'. Please add an image file to your folder.")
else:
    # Step 3: Preprocessing
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Step 4: Extraction
    print("Running Tesseract OCR Engine...\n")
    extracted_text = pytesseract.image_to_string(gray_image)
    
    # Step 5: Output
    print("--- EXTRACTED TEXT ---")
    print(extracted_text.strip())
    print("----------------------")