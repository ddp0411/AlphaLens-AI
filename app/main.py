from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from app.routes import dashboard, insights, recommendation

app = FastAPI(
    title="AlphaLens AI – Smart Investment Research Assistant",
    description="GenAI-powered financial analysis and recommendation tool",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard.router, prefix="/dashboard")
app.include_router(insights.router, prefix="/insights")
app.include_router(recommendation.router, prefix="/recommendation")

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
app.mount("/ui", StaticFiles(directory=FRONTEND_DIR, html=True), name="ui")


@app.get("/")
async def root():
    return RedirectResponse(url="/ui/")
