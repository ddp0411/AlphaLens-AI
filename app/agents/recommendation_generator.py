from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from app.llm.llm import get_llm

prompt = ChatPromptTemplate.from_template("""
Based on the risk summary and stock info below, generate a concise investment recommendation:

Risk Summary: {risk_summary}

Stock Info: {stock_info}

Give final verdict in format: [Buy/Hold/Sell] - Reason.
""")


def generate_recommendation(risk_summary: str, stock_info: dict) -> str:
    """Generate buy/hold/sell recommendation."""
    chain = prompt | get_llm(0.4) | StrOutputParser()
    return chain.invoke({"risk_summary": risk_summary, "stock_info": stock_info})
