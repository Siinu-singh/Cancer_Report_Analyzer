import pdfplumber
import pytesseract
import re


def extract_text_from_pdf(pdf_file):
    "Extract text from PDF using pdfplumber."
    try:
        text = ""
        pdf_file.seek(0)
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return clean_text(text) if text.strip() else None
    except Exception:
        return None





def extract_text_with_ocr(pdf_file):
    """Extract text using OCR for scanned PDFs."""
    try:
        text = ""
        pdf_file.seek(0)
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                img = page.within_bbox((0, 0, page.width, page.height)).to_image()
                page_text = pytesseract.image_to_string(
                    img.original, 
                    config='--psm 6 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ():.,/-'
                )
                if page_text:
                    text += page_text + "\n"
        return clean_text(text) if text.strip() else None
    except Exception:
        return None


def clean_text(text):
    """Clean and normalize extracted text."""
    if not text:
        return ""
    
    text = re.sub(r'(.)\1{3,}', r'\1', text)  # Remove excessive repetition
    text = re.sub(r'\s+', ' ', text)  # Normalize whitespace
    text = re.sub(r'[^\w\s®()≥<>:-]', ' ', text)  # Keep important characters
    
    return text.strip()


def is_text_corrupted(text):
    """Check if extracted text appears corrupted."""
    if not text or len(text) < 50:
        return True
    
    corruption_indicators = [
        'r egistra' in text.lower(),
        'P um Sc e' in text,
        len(re.findall(r'\be\s+\d{1,3}\s+CD\s+\d', text)) > 0,
        len(re.findall(r'\bP\s+um\s+Sc\s+e\b', text)) > 0,
        len([word for word in text.split() if len(word) == 1 and word.isalpha()]) > 3
    ]
    
    return any(corruption_indicators)


def process_pdf(pdf_file):
    """Extract text from PDF using fallback methods."""
    # Try pdfplumber first
    text = extract_text_from_pdf(pdf_file)
    
    if text and not is_text_corrupted(text):
        return text
    
    # Try OCR as fallback
    ocr_text = extract_text_with_ocr(pdf_file)
    if ocr_text:
        return ocr_text
    
    # Return best available text even if corrupted
    if text:
        return text
    
    raise Exception("Could not extract text from PDF")