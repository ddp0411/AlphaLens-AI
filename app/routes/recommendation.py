from fastapi import APIRouter, HTTPException

from app.chains.langgraph_pipeline import graph

router = APIRouter()


@router.get("/run")
def get_recommendation(symbol: str):
    try:
        result = graph.invoke({"symbol": symbol})
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    return result
