from typing import List, Dict, Any
from .memory_manager import MemoryManager


class MemoryRetriever:
    def __init__(self, persist_dir: str = ".chroma_db"):
        self.mm = MemoryManager(persist_dir=persist_dir)

    def retrieve(self, user_id: str, query_embedding: List[float], top_k: int = 10) -> List[Dict[str, Any]]:
        results = self.mm.vs.search(query_embedding, top_k)
        # results dict format from chroma: ids, distances, metadatas, documents
        ids = results.get("ids", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]
        out = []
        for i, eid in enumerate(ids):
            meta = metadatas[i] if i < len(metadatas) else {}
            out.append({
                "id": eid,
                "metadata": meta,
                "distance": distances[i] if i < len(distances) else None,
            })
        return out
