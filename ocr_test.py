import cv2
import numpy as np
import pytesseract

######## Preproceesing

###### function to get gray scale
def get_grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

###### removing noise
def remove_noise(image):
    return cv2.medianBlur(image,5)

##### thresholding

def thresholding(image):
    return cv2.threshold(img,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)


def ocr_core(image):
    text = pytesseract.image_to_string(image)
    return text

img = cv2.imread("pressure_gauge.jpg")
img = get_grayscale(img)
img = remove_noise(img)
img = thresholding(img)

#print(ocr_core(img))
