import pdfplumber
import os

def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract text content from a PDF file."""
    text_parts = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
    except Exception as e:
        raise RuntimeError(f"Failed to extract text from PDF: {e}")
    return "\n\n".join(text_parts)

def save_extracted_text(text: str, save_path: str) -> str:
    """Save extracted text to a .txt file."""
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    with open(save_path, 'w', encoding='utf-8') as f:
        f.write(text)
    return save_path

def load_extracted_text(text_path: str) -> str:
    """Load previously extracted text from file."""
    with open(text_path, 'r', encoding='utf-8') as f:
        return f.read()
