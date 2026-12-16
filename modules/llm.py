def _client(api_key):
    if not api_key:
        return None
    from google import genai
    return genai.Client(api_key=api_key)

def generate_answer(question, passages, api_key):
    if not passages:
        return "I couldn't find relevant passages in the uploaded papers."
    context = "\n\n".join(
        f"[Source: {p['source']}, page {p['page']}]\n{p['text']}"
        for p in passages
    )
    client = _client(api_key)
    if client is None:
        refs = "\n".join(f"- {p['source']}, page {p['page']}: {p['text'][:450]}" for p in passages)
        return ("No Gemini API key is configured, so a generated answer is unavailable. "
                "Here are the most relevant retrieved passages:\n\n" + refs)
    prompt = f"""Answer the question using only the supplied research-paper excerpts.
If the excerpts do not contain the answer, say so clearly. Do not invent facts.
Cite claims using the source name and page number in square brackets.

QUESTION:
{question}

EXCERPTS:
{context}
"""
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    return response.text or "The model returned an empty response."

def summarize_paper(text, filename, api_key):
    if not api_key:
        return "Add GEMINI_API_KEY to your .env file to generate an AI summary. PDF extraction and semantic search are available without it."
    client = _client(api_key)
    # Keep prompt within a practical context size for this starter implementation.
    excerpt = text[:45000]
    prompt = f"""Summarise this research paper titled/file-named {filename}.
Use these headings:
1. Research problem
2. Objectives and contributions
3. Methodology
4. Dataset / experimental setup (if stated)
5. Key findings
6. Limitations
7. Three questions a researcher should investigate further

Use only information present in the paper. Mark missing information as 'Not clearly stated'.
PAPER TEXT:
{excerpt}
"""
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    return response.text or "The model returned an empty response."
