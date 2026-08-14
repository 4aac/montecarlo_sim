import yfinance as yf
import pandas as pd
from pathlib import Path

Path("data/raw").mkdir(parents=True, exist_ok=True)

tickers = ["SPY", "LQD", "HYG", "TLT"]

for t in tickers:
    data = yf.Ticker(t).history(
        start="2007-01-01", end="2020-12-30", 
        interval="1d", auto_adjust=False
    )
    df = pd.DataFrame(data)
    df = df.reset_index()
    df = df[["Date", "Open", "High", "Low", 
             "Close", "Adj Close", "Volume"]]
    df.to_csv(path_or_buf = f"data/raw/{t}.csv" , sep=",")
print("Download finished")
