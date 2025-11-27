import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import os

def extract_text_from_pdf(file_path):
    """Extracts text from a PDF file."""
    text = ""
    try:
        doc = fitz.open(file_path)
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return ""

def extract_text_from_image(file_path):
    """Extracts text from an image file using Tesseract."""
    try:
        image = Image.open(file_path)
        text = pytesseract.image_to_string(image)
        return text
    except Exception as e:
        print(f"Error extracting text from Image: {e}")
        return ""

def extract_text(file_path, file_extension):
    """Dispatcher for text extraction based on file extension."""
    ext = file_extension.lower()
    if ext == 'pdf':
        return extract_text_from_pdf(file_path)
    elif ext in ['png', 'jpg', 'jpeg']:
        return extract_text_from_image(file_path)
    # Add support for docx/ppt if needed using python-docx / python-pptx
    return ""
