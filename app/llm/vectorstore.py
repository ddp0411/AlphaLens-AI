import os

from langchain_community.vectorstores import FAISS

from app.config import Config
from app.llm.embeddings import get_embeddings

_vectorstore = None


def get_vectorstore():
    """Load the FAISS index built by ingest_filings(). Returns None if it does not exist yet."""
    global _vectorstore
    if _vectorstore is None:
        if not os.path.exists(os.path.join(Config.VECTOR_DB_PATH, "index.faiss")):
            return None
        _vectorstore = FAISS.load_local(
            Config.VECTOR_DB_PATH, get_embeddings(), allow_dangerous_deserialization=True
        )
    return _vectorstore


def reset_vectorstore():
    global _vectorstore
    _vectorstore = None
