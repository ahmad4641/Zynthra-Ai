import logging
from app.vector.indexing import add_memory as add_memory_to_vector
from app.vector.search import semantic_search as semantic_search_vectors

logger = logging.getLogger(__name__)


def add_memory(user_id: str, memory_text: str):
    """Embeds and saves a memory to ChromaDB."""
    try:
        add_memory_to_vector(user_id, memory_text)
        logger.info(f"Added memory to vector store for user {user_id}: {memory_text}")
    except Exception as e:
        logger.error(f"Failed to add memory to vector store: {e}")


def semantic_search(user_id: str, query: str, k: int = 3) -> list[str]:
    """Retrieves top-k most semantically relevant memories for the user."""
    return semantic_search_vectors(user_id=user_id, query=query, k=k)
