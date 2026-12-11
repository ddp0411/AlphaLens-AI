from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings

from app.config import Config


@lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:
    """Local embeddings (Groq has no embeddings API). Model downloads on first use."""
    return HuggingFaceEmbeddings(model_name=Config.EMBEDDING_MODEL)
