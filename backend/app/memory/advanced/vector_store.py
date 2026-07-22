from typing import List, Optional, Dict, Any
try:
    import chromadb
    from chromadb.config import Settings
except Exception:
    chromadb = None


class VectorStore:
    """Simple ChromaDB-backed vector store wrapper.

    Stores items with metadata and returns ids for later retrieval.
    """

    def __init__(self, persist_directory: str = ".chroma_db"):
        if chromadb is None:
            raise RuntimeError("chromadb not installed. Run `pip install chromadb`")
        self.client = chromadb.PersistentClient(path=persist_directory)
        # collection name
        self.collection = self.client.get_or_create_collection(name="memories")

    def add(self, ids: List[str], embeddings: List[List[float]], metadatas: List[Dict[str, Any]], documents: Optional[List[str]] = None):
        self.collection.add(ids=ids, embeddings=embeddings, metadatas=metadatas, documents=documents or [])

    def search(self, query_embedding: List[float], top_k: int = 10):
        results = self.collection.query(query_embeddings=[query_embedding], n_results=top_k)
        # results contains ids, distances, metadatas, documents
        return results

    def delete(self, ids: List[str]):
        self.collection.delete(ids=ids)
