import yfinance as yf
from alpha_vantage.timeseries import TimeSeries

from app.config import Config

# Only the fields the LLM needs. The full yfinance .info dict is too big for the prompt.
YF_FIELDS = [
    "longName", "sector", "industry", "currentPrice", "previousClose", "marketCap",
    "trailingPE", "forwardPE", "pegRatio", "priceToBook", "beta", "dividendYield",
    "fiftyTwoWeekHigh", "fiftyTwoWeekLow", "fiftyDayAverage", "twoHundredDayAverage",
    "totalRevenue", "revenueGrowth", "earningsGrowth", "profitMargins", "operatingMargins",
    "returnOnEquity", "debtToEquity", "currentRatio", "freeCashflow", "totalCash", "totalDebt",
    "recommendationKey", "targetMeanPrice", "numberOfAnalystOpinions",
]


def fetch_stock_data(symbol: str) -> dict:
    """Fetch stock data from yfinance, plus Alpha Vantage quote if a key is set."""
    symbol = symbol.strip().upper()

    yf_data = {}
    try:
        info = yf.Ticker(symbol).info or {}
        yf_data = {k: info[k] for k in YF_FIELDS if info.get(k) is not None}
    except Exception as e:
        yf_data = {"error": str(e)}

    alpha_data = {}
    if Config.ALPHA_VANTAGE_API_KEY:
        try:
            alpha_data, _ = TimeSeries(key=Config.ALPHA_VANTAGE_API_KEY, output_format="json").get_quote_endpoint(symbol)
        except Exception as e:
            alpha_data = {"error": str(e)}

    return {"symbol": symbol, "yfinance": yf_data, "alpha_vantage": alpha_data}
