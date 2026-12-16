import streamlit as st
from modules.pdf_processor import extract_pages
from modules.text_chunker import chunk_pages
from modules.vector_store import build_index, search
from modules.llm import generate_answer, summarize_paper
from modules.config import get_settings

st.set_page_config(page_title="ResearchMate", page_icon="📚", layout="wide")

st.title("📚 ResearchMate")
st.caption("AI-powered research paper assistant")

settings = get_settings()
with st.sidebar:
    st.header("Settings")
    st.write("Embedding model:", settings.embedding_model)
    st.write("LLM:", "Gemini" if settings.gemini_api_key else "Not configured")
    st.info("Without a Gemini API key, you can still extract, index and retrieve passages. Add the key to enable generated answers and summaries.")

uploaded = st.file_uploader(
    "Upload one or more research papers (PDF)",
    type=["pdf"],
    accept_multiple_files=True,
)

if uploaded:
    all_chunks = []
    paper_pages = {}
    for pdf in uploaded:
        try:
            pages = extract_pages(pdf.getvalue())
            if not any(p["text"].strip() for p in pages):
                st.warning(f"No selectable text found in {pdf.name}. It may be a scanned PDF; OCR is not included in this version.")
                continue
            paper_pages[pdf.name] = pages
            all_chunks.extend(chunk_pages(pages, pdf.name))
            st.success(f"Processed {pdf.name}: {len(pages)} pages")
        except Exception as exc:
            st.error(f"Could not process {pdf.name}: {exc}")

    if all_chunks:
        with st.spinner("Creating semantic search index..."):
            index, metadata = build_index(all_chunks, settings.embedding_model)
        st.session_state["index"] = index
        st.session_state["metadata"] = metadata
        st.session_state["paper_pages"] = paper_pages
        st.session_state["paper_names"] = list(paper_pages.keys())
        st.success(f"Research library ready: {len(paper_pages)} paper(s), {len(metadata)} searchable passages.")

if "paper_pages" in st.session_state and st.session_state["paper_pages"]:
    tabs = st.tabs(["Ask your papers", "Paper summaries", "Retrieved passages"])
    with tabs[0]:
        question = st.text_input("Ask a question about your uploaded paper(s)", placeholder="What is the main contribution of this paper?")
        top_k = st.slider("Number of passages to retrieve", 1, 8, 4)
        if st.button("Get answer", type="primary", disabled=not question.strip()):
            with st.spinner("Searching papers and preparing an answer..."):
                matches = search(question, st.session_state["index"], st.session_state["metadata"], settings.embedding_model, top_k)
                answer = generate_answer(question, matches, settings.gemini_api_key)
            st.markdown("### Answer")
            st.write(answer)
            st.markdown("### Sources")
            for m in matches:
                st.markdown(f"**{m['source']} — page {m['page']}**")
                st.caption(m["text"][:900])

    with tabs[1]:
        selected = st.selectbox("Choose a paper", st.session_state["paper_names"])
        if st.button("Generate summary"):
            pages = st.session_state["paper_pages"][selected]
            full_text = "\n".join(p["text"] for p in pages)
            with st.spinner("Summarising paper..."):
                summary = summarize_paper(full_text, selected, settings.gemini_api_key)
            st.markdown(summary)

    with tabs[2]:
        query = st.text_input("Search for relevant passages", key="passage_query")
        if st.button("Search passages", disabled=not query.strip()):
            results = search(query, st.session_state["index"], st.session_state["metadata"], settings.embedding_model, 6)
            for item in results:
                st.markdown(f"**{item['source']} — page {item['page']} (score: {item['score']:.3f})**")
                st.write(item["text"])

st.divider()
st.caption("ResearchMate is an academic assistance tool. Verify generated claims against the original papers before citing them.")
