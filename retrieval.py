"""Local passage retrieval. Only the public sample index is cached."""
import os
import re
from functools import lru_cache
from pathlib import Path

SAMPLE = Path(__file__).parent / "data" / "sample_contract.txt"


def passages(text):
    result = []
    for paragraph in re.split(r"\n\s*\n", text.strip()):
        paragraph = paragraph.strip()
        for offset in range(0, len(paragraph), 450):
            piece = paragraph[offset:offset + 500].strip()
            if piece:
                result.append(piece)
            if offset + 500 >= len(paragraph):
                break
    return result


@lru_cache(maxsize=1)
def encoder():
    from langchain_huggingface import HuggingFaceEmbeddings
    return HuggingFaceEmbeddings(
        model_name=os.getenv("MINILM_PATH", "sentence-transformers/all-MiniLM-L6-v2"),
        encode_kwargs={"normalize_embeddings": True})


def build_index(text):
    from langchain_community.vectorstores import FAISS
    parts = passages(text)
    return FAISS.from_texts(parts, encoder(), metadatas=[
        {"passage": i} for i in range(1, len(parts) + 1)])


@lru_cache(maxsize=1)
def sample_index():
    return build_index(SAMPLE.read_text(encoding="utf-8"))


def retrieve(question, text=None):
    index = sample_index() if text is None else build_index(text)
    hits = index.similarity_search(question, k=min(2, index.index.ntotal))
    return [{"passage": d.metadata["passage"], "text": d.page_content} for d in hits]
