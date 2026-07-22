import os
import logging
import chromadb
from chromadb.utils import embedding_functions

logger = logging.getLogger(__name__)

# Directory for persistent Chroma vector database storage.
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".chroma_db")
client = chromadb.PersistentClient(path=DB_PATH)

# Use a local SentenceTransformers embedding model.
sentence_transformer_ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

collection = client.get_or_create_collection(
    name="user_memories",
    embedding_function=sentence_transformer_ef,
)


def get_collection():
    return collection
