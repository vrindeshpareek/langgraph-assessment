import pandas as pd

def calculate_sma(prices: pd.Series, window: int) -> float:
    """Calculate Simple Moving Average."""
    if len(prices) < window:
        return float("nan")
    return round(prices.tail(window).mean(), 2)

def calculate_rsi(prices: pd.Series, period: int = 14) -> float:
    """Calculate RSI."""
    if len(prices) < period + 1:
        return float("nan")

    delta = prices.diff().dropna()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(alpha=1 / period, min_periods=period).mean().iloc[-1]
    avg_loss = loss.ewm(alpha=1 / period, min_periods=period).mean().iloc[-1]

    if avg_loss == 0:
        return 100.0

    rs = avg_gain / avg_loss

    return round(100 - (100 / (1 + rs)), 2)

def generate_recommendation(sma10: float, sma20: float, rsi: float) -> str:
    """Generate BUY / HOLD / SELL recommendation."""

    import math

    if any(math.isnan(v) for v in [sma10, sma20, rsi]):
        return "INSUFFICIENT DATA"

    if sma10 > sma20 and rsi < 70:
        return "BUY"

    elif sma10 < sma20 and rsi > 30:
        return "SELL"

    else:
        return "HOLD"