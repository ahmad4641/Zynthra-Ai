from typing import List
try:
    from sentence_transformers import SentenceTransformer
except Exception:
    SentenceTransformer = None


class EmbeddingService:
    """Wraps SentenceTransformer to produce embeddings.

    Falls back to raising a clear error if package is not installed.
    """

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        if SentenceTransformer is None:
            raise RuntimeError("sentence-transformers not installed. Run `pip install sentence-transformers`")
        self.model = SentenceTransformer(model_name)

    def embed(self, texts: List[str]) -> List[List[float]]:
        """Return embeddings for a list of texts."""
        if not texts:
            return []
        embs = self.model.encode(texts, show_progress_bar=False, convert_to_numpy=False)
        # ensure lists
        return [list(e) for e in embs]
