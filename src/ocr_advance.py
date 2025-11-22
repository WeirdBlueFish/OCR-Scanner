import cv2
import pytesseract
from PIL import Image
import numpy as np

image = cv2.imread('invoice.jpg')

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]

cv2.imshow("Processed Image", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()

filename = "{}.png".format("temp_processed")
cv2.imwrite(filename, gray)

text = pytesseract.image_to_string(Image.open(filename))

print("--- Final Output ---")
print(text)

import os
os.remove(filename)