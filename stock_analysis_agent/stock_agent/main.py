from stock_agent.graph import stock_agent

from stock_agent.components.state import StockAgentState

def run(ticker: str) -> str:

    state = StockAgentState(
        ticker=ticker,
        raw_data=None,
        indicators=None,
        report=None
    )

    final_state = stock_agent.invoke(state)

    return final_state["report"]

if __name__ == "__main__":

    symbol = input(
        "Enter stock ticker (e.g. AAPL): "
    ).strip().upper()

    print(run(symbol))