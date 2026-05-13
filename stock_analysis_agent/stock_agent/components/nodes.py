import yfinance as yf
import pandas as pd

from datetime import datetime, timedelta

from stock_agent.components.state import StockAgentState
from stock_agent.components.utils import (
    calculate_sma,
    calculate_rsi,
    generate_recommendation
)

def fetch_stock_data(state: StockAgentState) -> StockAgentState:
    """Fetch stock data."""

    ticker = state["ticker"].strip().upper()

    end_date = datetime.today()
    start_date = end_date - timedelta(days=60)

    try:
        data = yf.download(
            ticker,
            start=start_date.strftime("%Y-%m-%d"),
            end=end_date.strftime("%Y-%m-%d"),
            progress=False
        )

        if data.empty:
            raise ValueError(f"No data found for ticker '{ticker}'")

        state["raw_data"] = {
            "ticker": ticker,
            "close": data["Close"].squeeze().tolist(),
            "latest_price": round(float(data["Close"].squeeze().iloc[-1]), 2),
            "period_high": round(float(data["High"].squeeze().max()), 2),
            "period_low": round(float(data["Low"].squeeze().min()), 2),
        }

    except Exception as e:
        raise Exception(f"Failed to fetch data: {str(e)}")

    return state


def calculate_indicators(state: StockAgentState) -> StockAgentState:
    """Calculate SMA and RSI."""

    close_prices = pd.Series(state["raw_data"]["close"])

    sma10 = calculate_sma(close_prices, 10)
    sma20 = calculate_sma(close_prices, 20)

    rsi14 = calculate_rsi(close_prices, 14)

    recommendation = generate_recommendation(
        sma10,
        sma20,
        rsi14
    )

    state["indicators"] = {
        "sma10": sma10,
        "sma20": sma20,
        "rsi14": rsi14,
        "recommendation": recommendation
    }

    return state


def generate_report(state: StockAgentState) -> StockAgentState:
    """Generate final report."""

    raw = state["raw_data"]
    ind = state["indicators"]

    rec = ind["recommendation"]

    report = f"""
============================================================
STOCK ANALYSIS REPORT — {raw['ticker']}
============================================================

Latest Price : ${raw['latest_price']}
60-Day High  : ${raw['period_high']}
60-Day Low   : ${raw['period_low']}

Technical Indicators
--------------------
SMA (10-day) : ${ind['sma10']}
SMA (20-day) : ${ind['sma20']}
RSI (14-day) : {ind['rsi14']}

Recommendation : {rec}

============================================================
"""

    state["report"] = report

    return state