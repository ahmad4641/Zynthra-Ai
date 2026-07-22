import logging
from app.vector.chroma import get_collection

logger = logging.getLogger(__name__)


def semantic_search(user_id: str, query: str, k: int = 5) -> list[str]:
    """Retrieve the top-k most semantically relevant vectors for the user."""
    try:
        collection = get_collection()
        results = collection.query(
            query_texts=[query],
            n_results=k,
            where={"user_id": user_id},
        )
        documents = results.get("documents")
        if not documents or not documents[0]:
            return []
        return documents[0]
    except Exception as e:
        logger.error(f"Semantic search failed: {e}")
        return []
