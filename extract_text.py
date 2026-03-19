import re
import pytesseract

def clean_text(text):
    # Replace multiple spaces with a single space
    text = re.sub(r'\s+', ' ', text)
    
    # Remove space before punctuation
    text = re.sub(r'\s([.,;:!?\'’])', r'\1', text)
    
    # Remove spaces around apostrophes and French quotes
    text = re.sub(r'([\'’])\s', r'\1', text)  # Remove space after apostrophes
    text = re.sub(r'\s([\'’])', r'\1', text)  # Remove space before apostrophes
    
    return text

def extract_text(image_path):
    extracted_text = pytesseract.image_to_string(image_path)
    print("Extracted Text: ")
    print(extracted_text)
    cleaned_text = clean_text(extracted_text)
    print("Cleaned Text: ")
    print(cleaned_text)
    return cleaned_text    

