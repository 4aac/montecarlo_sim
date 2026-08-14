from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

import pandas as pd

from src.portfolio import create_portfolio

INIT_CAPITAL = 100_000_000
DEBT = 92_000_000

tickers = [
    ("HYG", 45),
    ("LQD", 25),
    ("SPY", 20),
    ("TLT", 10)
]

Path("data/processed").mkdir(parents=True, exist_ok=True)

prices = pd.read_csv("data/processed/daily_prices.csv", index_col="Date")
daily_portfolio = create_portfolio(INIT_CAPITAL, tickers, prices, DEBT)
daily_portfolio.to_csv("data/processed/portfolio_evolution.csv", index_label="Date")

