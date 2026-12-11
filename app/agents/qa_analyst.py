from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from app.llm.llm import get_llm
from app.llm.vectorstore import get_vectorstore

prompt = ChatPromptTemplate.from_template("""
Answer the question using only the SEC filing excerpts below.
If the answer is not in them, say you don't know.

Excerpts:
{context}

Question: {question}
""")


def answer_query(query: str) -> str:
    """Answer natural language financial queries using vectorized SEC filings."""
    vs = get_vectorstore()
    if vs is None:
        return ("No SEC filings indexed yet. Put PDFs in data/sec_filings/ and run "
                "`python -m app.llm.summarizer` (or POST /insights/ingest).")
    docs = vs.similarity_search(query, k=3)
    context = "\n\n---\n\n".join(d.page_content for d in docs)
    chain = prompt | get_llm(0.3) | StrOutputParser()
    return chain.invoke({"context": context, "question": query})
