import logging
from app.vector.chroma import sentence_transformer_ef

logger = logging.getLogger(__name__)


def embed_text(text: str) -> list[float]:
    """Create an embedding vector for the provided text."""
    try:
        return sentence_transformer_ef.embed_documents([text])[0]
    except Exception as e:
        logger.error(f"Embedding failed: {e}")
        raise
