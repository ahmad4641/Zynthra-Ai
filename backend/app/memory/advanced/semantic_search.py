from typing import List, Dict
from .embedding_service import EmbeddingService
from .memory_retriever import MemoryRetriever


class SemanticSearchService:
    def __init__(self, persist_dir: str = ".chroma_db"):
        self.embed = EmbeddingService()
        self.retriever = MemoryRetriever(persist_dir=persist_dir)

    def search(self, user_id: str, query: str, top_k: int = 10) -> List[Dict]:
        q_emb = self.embed.embed([query])[0]
        results = self.retriever.retrieve(user_id=user_id, query_embedding=q_emb, top_k=top_k)
        return results
