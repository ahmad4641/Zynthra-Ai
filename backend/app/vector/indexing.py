import uuid
import logging
from app.vector.chroma import get_collection

logger = logging.getLogger(__name__)


def add_memory(user_id: str, text: str, metadata: dict | None = None) -> str:
    """Add a single text entry to the Chroma vector store."""
    try:
        collection = get_collection()
        memory_id = str(uuid.uuid4())
        metadata = metadata.copy() if metadata else {}
        metadata.update({"user_id": user_id})

        collection.add(
            documents=[text],
            metadatas=[metadata],
            ids=[memory_id],
        )
        logger.info(f"Added vector memory {memory_id} for user {user_id}")
        return memory_id
    except Exception as e:
        logger.error(f"Failed to add memory to ChromaDB: {e}")
        raise


def add_documents(user_id: str, texts: list[str], metadata: dict | None = None) -> list[str]:
    """Add multiple text documents to the Chroma vector store."""
    ids = []
    for text in texts:
        ids.append(add_memory(user_id, text, metadata=metadata))
    return ids
