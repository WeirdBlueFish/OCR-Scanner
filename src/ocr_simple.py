from PIL import Image
import pytesseract

img = Image.open('test_text.png')

text = pytesseract.image_to_string(img)

print("--- Extracted Text ---")
print(text)
print("----------------------")

with open('result.txt', 'w') as f:
    f.write(text)
    print("Text saved to result.txt")