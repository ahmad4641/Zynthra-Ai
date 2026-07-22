from typing import List, Dict, Any, Optional
try:
    import chromadb
except Exception:
    chromadb = None


class VectorStore:
    def __init__(self, persist_directory: str = ".kb_chroma"):
        if chromadb is None:
            raise RuntimeError("chromadb not installed. Run `pip install chromadb`")
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.col = self.client.get_or_create_collection(name="knowledge")

    def add(self, ids: List[str], embeddings: List[List[float]], metadatas: List[Dict[str, Any]], documents: Optional[List[str]] = None):
        self.col.add(ids=ids, embeddings=embeddings, metadatas=metadatas, documents=documents or [])

    def query(self, query_embedding: List[float], top_k: int = 10):
        return self.col.query(query_embeddings=[query_embedding], n_results=top_k)

    def delete(self, ids: List[str]):
        self.col.delete(ids=ids)

    def get_all(self):
        return self.col.get()
