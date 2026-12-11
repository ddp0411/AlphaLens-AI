import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import Config
from app.llm.embeddings import get_embeddings
from app.llm.vectorstore import reset_vectorstore


def ingest_filings() -> int:
    """Read PDFs from data/sec_filings, split them, and save a FAISS index. Returns chunk count."""
    docs = []
    os.makedirs(Config.SEC_FILINGS_PATH, exist_ok=True)
    for file in os.listdir(Config.SEC_FILINGS_PATH):
        if file.lower().endswith(".pdf"):
            docs.extend(PyPDFLoader(os.path.join(Config.SEC_FILINGS_PATH, file)).load())
    if not docs:
        raise RuntimeError(f"No PDF files found in {Config.SEC_FILINGS_PATH}")

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    texts = splitter.split_documents(docs)
    db = FAISS.from_documents(texts, get_embeddings())
    db.save_local(Config.VECTOR_DB_PATH)
    reset_vectorstore()
    return len(texts)


if __name__ == "__main__":
    print(f"Indexed {ingest_filings()} chunks into {Config.VECTOR_DB_PATH}")
