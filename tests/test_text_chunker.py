from modules.text_chunker import chunk_pages

def test_chunk_pages_preserves_source_and_page():
    pages = [{"page": 2, "text": "A " * 1200}]
    chunks = chunk_pages(pages, "paper.pdf", chunk_size=100, overlap=20)
    assert len(chunks) > 1
    assert all(c["source"] == "paper.pdf" for c in chunks)
    assert all(c["page"] == 2 for c in chunks)
    assert all(c["text"] for c in chunks)
