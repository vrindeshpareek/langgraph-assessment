from langgraph.graph import StateGraph, START, END

from stock_agent.components.state import StockAgentState

from stock_agent.components.nodes import (
    fetch_stock_data,
    calculate_indicators,
    generate_report
)

builder = StateGraph(StockAgentState)

builder.add_node("fetch_stock_data", fetch_stock_data)
builder.add_node("calculate_indicators", calculate_indicators)
builder.add_node("generate_report", generate_report)

builder.add_edge(START, "fetch_stock_data")

builder.add_edge(
    "fetch_stock_data",
    "calculate_indicators"
)

builder.add_edge(
    "calculate_indicators",
    "generate_report"
)

builder.add_edge("generate_report", END)

stock_agent = builder.compile()