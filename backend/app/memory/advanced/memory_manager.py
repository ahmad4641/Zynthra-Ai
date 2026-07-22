import json
import os
import uuid
from typing import Dict, Any, Optional, List

from .embedding_service import EmbeddingService
from .vector_store import VectorStore

DB_PATH = os.path.join(os.path.dirname(__file__), "_mem_metadata.json")


class MemoryManager:
    """Lightweight memory manager that stores metadata locally and uses VectorStore for vectors."""

    def __init__(self, persist_dir: str = ".chroma_db"):
        self.embed = EmbeddingService()
        self.vs = VectorStore(persist_directory=persist_dir)
        if not os.path.exists(DB_PATH):
            with open(DB_PATH, "w", encoding="utf-8") as f:
                json.dump({}, f)

    def _load_meta(self) -> Dict[str, Any]:
        with open(DB_PATH, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save_meta(self, data: Dict[str, Any]):
        with open(DB_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def save_memory(self, user_id: str, category: str, content: str, importance: int = 25) -> str:
        """Encode content, store embedding in vector store and metadata locally.

        Returns embedding id.
        """
        emb = self.embed.embed([content])[0]
        embedding_id = str(uuid.uuid4())
        meta = {
            "user_id": user_id,
            "category": category,
            "content": content,
            "importance": importance,
        }
        # add to vector store
        self.vs.add(ids=[embedding_id], embeddings=[emb], metadatas=[meta], documents=[content])
        # persist metadata
        md = self._load_meta()
        md[embedding_id] = meta
        self._save_meta(md)
        return embedding_id

    def get_metadata(self, embedding_id: str) -> Optional[Dict[str, Any]]:
        md = self._load_meta()
        return md.get(embedding_id)

    def delete_memory(self, embedding_id: str) -> bool:
        md = self._load_meta()
        if embedding_id in md:
            self.vs.delete(ids=[embedding_id])
            del md[embedding_id]
            self._save_meta(md)
            return True
        return False

    def list_memories(self, user_id: Optional[str] = None) -> List[Dict[str, Any]]:
        md = self._load_meta()
        items = []
        for eid, data in md.items():
            if user_id is None or data.get("user_id") == user_id:
                items.append({"id": eid, **data})
        return items
