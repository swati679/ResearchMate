# ResearchMate — AI-Powered Research Paper Assistant

A starter M.Tech minor-project application for uploading academic PDFs, extracting text, indexing passages with semantic embeddings, asking questions using retrieval-augmented generation (RAG), and generating structured summaries.

## Current features

- Upload one or more text-based PDF research papers.
- Extract page-wise text using PyMuPDF.
- Split text into overlapping chunks while preserving paper and page metadata.
- Generate embeddings with Sentence Transformers.
- Retrieve relevant passages using FAISS.
- Ask grounded questions using Gemini 2.5 Flash (requires an API key).
- Generate structured paper summaries (requires an API key).
- Browse retrieved passages and their source pages.

## Requirements

- Python 3.10–3.12 recommended.
- Internet connection for installing packages and downloading the embedding model on first run.
- Gemini API key is optional for extraction and retrieval, but required for generated answers and summaries.

## Setup (Windows PowerShell)

```powershell
cd ResearchMate
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and add your Gemini API key:

```env
GEMINI_API_KEY=your_key_here
```

Get a key from https://aistudio.google.com/app/apikey. Never commit `.env` or share your API key.

## Run

```powershell
streamlit run app.py
```

Open the local URL printed in the terminal (usually http://localhost:8501).

## Suggested first test

Use a text-based research-paper PDF (not a scanned image PDF). Upload it, wait for the semantic index to finish, then:
1. Ask a question whose answer is explicitly stated in the paper.
2. Inspect the retrieved source passages and page numbers.
3. Generate a structured summary.
4. Ask a question whose answer is absent and check whether the assistant admits that the paper does not say.

## Known limitations of this starter version

- Scanned PDFs need OCR; OCR is not included yet.
- Text extraction may not preserve complex tables, equations, columns, or figure captions perfectly.
- Summarisation currently sends a bounded text excerpt to the LLM; very long papers may be truncated.
- Retrieval scores are similarity scores, not calibrated probabilities.
- The app builds the index in memory each time papers are uploaded; persistent library management is a future improvement.
- Always verify answers and citations against the original paper. This is a research aid, not an authoritative source.

## Next development milestones

1. Add OCR for scanned PDFs.
2. Improve chunking (section-aware and token-based chunking).
3. Add persistent document/vector storage.
4. Improve citations with clickable page navigation.
5. Add multi-paper comparison.
6. Evaluate retrieval quality (Recall@k / MRR) and answer faithfulness using a small manually checked question set.
7. Add automated tests and a project report.

## Project structure

```text
ResearchMate/
├── app.py
├── requirements.txt
├── .env.example
├── README.md
├── modules/
│   ├── config.py
│   ├── pdf_processor.py
│   ├── text_chunker.py
│   ├── vector_store.py
│   └── llm.py
├── data/
│   ├── uploaded_papers/
│   └── vector_store/
└── tests/
```

## Academic integrity

Use the tool to support reading and analysis. Independently verify all generated summaries, claims, and references. Do not present generated text as your own analysis without checking it and following your institution's academic-integrity rules.
