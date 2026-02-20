import pymupdf 

def extract_text(pdf_path):
    """Extracts text from a PDF file."""
    text = ""
    try:
        with pymupdf.open(pdf_path) as doc:
            for page in doc:
                text += page.get_text() + "\n"
    except Exception as e:
        print(f"❌ Error reading {pdf_path}: {e}")
    return text