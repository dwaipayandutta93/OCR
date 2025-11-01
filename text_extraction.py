import cv2
import pytesseract
from PIL import Image
import numpy as np


# If you don't have tesseract executable in your PATH, include the following:
# pytesseract.pytesseract.tesseract_cmd = r'<full_path_to_your_tesseract_executable>'

def preprocess_image(image_path):
    """Preprocess the image to improve OCR accuracy"""
    # Read image using OpenCV
    img = cv2.imread(image_path)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply thresholding to create binary image
    thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]

    # Remove noise with morphological operations
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)

    # Invert the image back
    processed_img = 255 - opening

    return processed_img
image_path = "pres_1.png"
#preprocess_image("pres_1.png")

processed_img = preprocess_image(image_path)
cv2.imwrite('processed.png', processed_img)

