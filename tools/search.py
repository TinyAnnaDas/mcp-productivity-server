import os
import glob
from pydantic import BaseModel
import faiss
import numpy as np
from anthropic import Anthropic

client = Anthropic()

# In-memory index — loaded once at import time
_index = None
_chunks: list[dict] = []  # {"text": str, "source": str}


def _get_embedding(text: str) -> list[float]:
    """Get embedding via Anthropic (placeholder — swap for a real embed model)."""
    # Anthropic doesn't have a native embedding endpoint; use a simple hash-based
    # stub for scaffolding. Replace with OpenAI / sentence-transformers etc.
    import hashlib
    seed = int(hashlib.md5(text.encode()).hexdigest(), 16) % (2**32)
    rng = np.random.default_rng(seed)
    return rng.random(384).astype("float32").tolist()


def _build_index(notes_dir: str = "data/notes") -> None:
    global _index, _chunks

    if not os.path.isdir(notes_dir):
        os.makedirs(notes_dir, exist_ok=True)
        _index = faiss.IndexFlatL2(384)
        return

    md_files = glob.glob(os.path.join(notes_dir, "**/*.md"), recursive=True)
    vectors = []
    for path in md_files:
        with open(path) as f:
            text = f.read()
        for para in text.split("\n\n"):
            para = para.strip()
            if para:
                _chunks.append({"text": para, "source": path})
                vectors.append(_get_embedding(para))

    dim = 384
    _index = faiss.IndexFlatL2(dim)
    if vectors:
        matrix = np.array(vectors, dtype="float32")
        _index.add(matrix)


_build_index()


class SearchInput(BaseModel):
    query: str
    top_k: int = 5


async def search_notes(query: str, top_k: int = 5) -> list[dict]:
    """Semantic search over local markdown notes."""
    global _index, _chunks

    if _index is None or _index.ntotal == 0:
        return [{"text": "No notes indexed yet.", "source": "", "score": 0.0}]

    vec = np.array([_get_embedding(query)], dtype="float32")
    distances, indices = _index.search(vec, min(top_k, _index.ntotal))

    results = []
    for dist, idx in zip(distances[0], indices[0]):
        if idx == -1:
            continue
        results.append({
            "text": _chunks[idx]["text"],
            "source": _chunks[idx]["source"],
            "score": float(dist),
        })
    return results
