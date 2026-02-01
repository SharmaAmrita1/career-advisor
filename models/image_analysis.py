import pytesseract
from PIL import Image

# ADD THIS LINE (very important)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def analyze_image(image_path):
    text = pytesseract.image_to_string(Image.open(image_path))
    return text.lower()
