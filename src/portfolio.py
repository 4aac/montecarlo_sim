import pandas as pd
from typing import List, Tuple


def create_portfolio(
    init_capital: int,
    perc: List[Tuple[str, int]],
    prices: pd.DataFrame,
    debt: int,
) -> pd.DataFrame:
    
    # Check weight
    total_weight = sum(p[1] for p in perc)
    if total_weight != 100:
        raise ValueError(f"Portfolio weights must add up to 100, got {total_weight}")


    tickers = [ticker for ticker, _ in perc]

    # Initial capital per ticker
    initial_values = pd.Series(
        {ticker: init_capital * weight / 100 for ticker, weight in perc}
    )

    # Shares per ticker
    prices = prices[tickers]
    first_prices = prices.iloc[0]
    shares = initial_values / first_prices

    daily_portfolio = pd.DataFrame(index=prices.index)

    # Ticker value
    for ticker in tickers:
        column = f"{ticker}_Value"
        daily_portfolio[column] = prices[ticker] * shares[ticker]

    # Portfolio stats
    daily_portfolio["Portfolio_Value"] = daily_portfolio[[f"{ticker}_Value" for ticker in tickers]].sum(axis=1)
    daily_portfolio["Daily_PnL"] = daily_portfolio["Portfolio_Value"].diff()
    daily_portfolio["Cumulative_PnL"] = daily_portfolio["Portfolio_Value"] - init_capital
    daily_portfolio["Daily_Portfolio_Return"] = daily_portfolio["Portfolio_Value"] / daily_portfolio["Portfolio_Value"].shift(1) - 1
    daily_portfolio["Cumulative_Portfolio_Return"] = daily_portfolio["Portfolio_Value"] / init_capital - 1
    daily_portfolio["Drawdown"] = daily_portfolio["Portfolio_Value"] / daily_portfolio["Portfolio_Value"].cummax() - 1
    daily_portfolio["Debt"] = debt
    daily_portfolio["Remaining_Capital"] = daily_portfolio["Portfolio_Value"] - debt

    return daily_portfolio
