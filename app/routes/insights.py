from fastapi import APIRouter, HTTPException

from app.agents.qa_analyst import answer_query
from app.llm.summarizer import ingest_filings

router = APIRouter()


@router.get("/ask")
def query_qa(query: str):
    try:
        return {"answer": answer_query(query)}
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ingest")
def ingest():
    try:
        return {"chunks_indexed": ingest_filings()}
    except RuntimeError as e:
        raise HTTPException(status_code=400, detail=str(e))
