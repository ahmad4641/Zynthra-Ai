import logging
from app.memory.vector_store import semantic_search

logger = logging.getLogger(__name__)


def retrieve_relevant_memories(user_id: str, query: str, top_k: int = 5) -> list[str]:
    """Retrieve the top-k most relevant memory texts for the user."""
    try:
        return semantic_search(user_id=user_id, query=query, k=top_k)
    except Exception as e:
        logger.error(f"Memory retrieval failed: {e}")
        return []
