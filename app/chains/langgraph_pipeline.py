from typing import TypedDict

from langgraph.graph import END, StateGraph

from app.agents.data_collector import fetch_stock_data
from app.agents.recommendation_generator import generate_recommendation
from app.agents.risk_analyzer import analyze_risk


class PipelineState(TypedDict, total=False):
    symbol: str
    stock_info: dict
    risk_summary: str
    recommendation: str


def fetch_node(state: PipelineState) -> PipelineState:
    return {"stock_info": fetch_stock_data(state["symbol"])}


def risk_node(state: PipelineState) -> PipelineState:
    return {"risk_summary": analyze_risk(state["stock_info"])}


def recommend_node(state: PipelineState) -> PipelineState:
    return {"recommendation": generate_recommendation(state["risk_summary"], state["stock_info"])}


def build_graph():
    builder = StateGraph(PipelineState)
    builder.add_node("Fetch", fetch_node)
    builder.add_node("Risk", risk_node)
    builder.add_node("Recommend", recommend_node)

    builder.set_entry_point("Fetch")
    builder.add_edge("Fetch", "Risk")
    builder.add_edge("Risk", "Recommend")
    builder.add_edge("Recommend", END)
    return builder.compile()


graph = build_graph()
