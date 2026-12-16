import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

_MODEL_CACHE = {}

def get_model(model_name):
    if model_name not in _MODEL_CACHE:
        _MODEL_CACHE[model_name] = SentenceTransformer(model_name)
    return _MODEL_CACHE[model_name]

def build_index(chunks, model_name):
    if not chunks:
        raise ValueError("No text chunks were generated from the uploaded PDFs.")
    model = get_model(model_name)
    vectors = model.encode(
        [c["text"] for c in chunks],
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    ).astype("float32")
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    return index, chunks

def search(query, index, metadata, model_name, top_k=4):
    model = get_model(model_name)
    vector = model.encode([query], convert_to_numpy=True, normalize_embeddings=True).astype("float32")
    scores, ids = index.search(vector, min(top_k, len(metadata)))
    results = []
    for score, idx in zip(scores[0], ids[0]):
        if idx < 0:
            continue
        item = dict(metadata[int(idx)])
        item["score"] = float(score)
        results.append(item)
    return results
