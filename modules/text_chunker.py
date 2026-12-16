def chunk_pages(pages, source, chunk_size=900, overlap=150):
    """Create overlapping character-based chunks while retaining source page metadata."""
    chunks = []
    for page in pages:
        text = " ".join(page["text"].split())
        if not text:
            continue
        start = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            piece = text[start:end].strip()
            if piece:
                chunks.append({
                    "text": piece,
                    "source": source,
                    "page": page["page"],
                })
            if end == len(text):
                break
            start = max(end - overlap, start + 1)
    return chunks
