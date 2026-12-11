from functools import lru_cache

from langchain_groq import ChatGroq

from app.config import Config


@lru_cache(maxsize=None)
def get_llm(temperature: float = 0.3) -> ChatGroq:
    """Shared Groq chat model. Created on first use so the app starts without a key."""
    if not Config.GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is not set. Add it to the .env file.")
    return ChatGroq(model=Config.GROQ_MODEL, temperature=temperature, api_key=Config.GROQ_API_KEY)
