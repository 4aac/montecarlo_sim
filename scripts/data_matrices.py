import pandas as pd
from pathlib import Path


RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")

data_files = [f.stem for f in RAW_PATH.glob("*.csv")]


def daily_prices():
    """Daily adjusted closing price."""
    prices = []

    for ticker in data_files:
        df = pd.read_csv(RAW_PATH / f"{ticker}.csv", parse_dates=["Date"])
        ticker_prices = df.set_index("Date")["Adj Close"].rename(ticker)
        prices.append(ticker_prices)

    if not prices:
        raise FileNotFoundError(f"No CSV files found in {RAW_PATH}")

    return pd.concat(prices, axis=1, join="inner").dropna()


def daily_returns(prices):
    """Daily return %."""
    return prices / prices.shift(1) - 1


PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

prices = daily_prices()
returns = daily_returns(prices).dropna()

prices.to_csv(PROCESSED_PATH / "daily_prices.csv", index_label="Date")
returns.to_csv(PROCESSED_PATH / "daily_returns.csv", index_label="Date")

print("Data matrices created")
