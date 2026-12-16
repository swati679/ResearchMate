import fitz

def extract_pages(pdf_bytes: bytes):
    """Extract selectable text from a PDF, preserving 1-based page numbers."""
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages = []
    for page_number, page in enumerate(doc, start=1):
        pages.append({"page": page_number, "text": page.get_text("text") or ""})
    doc.close()
    return pages
