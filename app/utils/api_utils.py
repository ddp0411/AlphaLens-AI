import os

import requests


def get_market_news():
    """Needs FMP_API_KEY in .env (financialmodelingprep.com). Not used by the app yet."""
    key = os.getenv("FMP_API_KEY")
    if not key:
        return {"error": "FMP_API_KEY not set"}
    url = f"https://financialmodelingprep.com/api/v3/stock_news?limit=5&apikey={key}"
    return requests.get(url, timeout=15).json()
