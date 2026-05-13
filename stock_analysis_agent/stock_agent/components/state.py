from typing import Optional, Dict, Any
from typing_extensions import TypedDict

class StockAgentState(TypedDict):
    """State schema for the Stock Market Analysis Agent."""

    # Input
    ticker: str

    # Intermediate
    raw_data: Optional[Dict[str, Any]]
    indicators: Optional[Dict[str, Any]]

    # Output
    report: Optional[str]