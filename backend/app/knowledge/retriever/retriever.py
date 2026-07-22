from typing import List, Dict, Any
from ..embedding.embedding_service import EmbeddingService
from ..vector.vector_store import VectorStore


class Retriever:
    def __init__(self, persist_dir: str = ".kb_chroma"):
        self.embed = EmbeddingService()
        self.vs = VectorStore(persist_directory=persist_dir)

    def retrieve(self, user_id: str, query: str, top_k: int = 10) -> List[Dict[str, Any]]:
        q_emb = self.embed.embed([query])[0]
        res = self.vs.query(q_emb, top_k)
        ids = res.get("ids", [[]])[0]
        metadatas = res.get("metadatas", [[]])[0]
        distances = res.get("distances", [[]])[0]
        out = []
        for i, eid in enumerate(ids):
            out.append({
                "id": eid,
                "metadata": metadatas[i] if i < len(metadatas) else {},
                "distance": distances[i] if i < len(distances) else None,
            })
        return out
