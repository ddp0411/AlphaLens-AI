from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from app.llm.llm import get_llm

prompt = ChatPromptTemplate.from_template("""
Given the following stock data, identify potential financial risks:

{stock_info}

Provide a short risk summary (5 bullet points max).
""")


def analyze_risk(stock_info: dict) -> str:
    """Analyze financial risk from stock data."""
    chain = prompt | get_llm(0.3) | StrOutputParser()
    return chain.invoke({"stock_info": stock_info})
