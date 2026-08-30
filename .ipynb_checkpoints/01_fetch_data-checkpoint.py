"""
Step 1: Fetch historical stock data for Indian large-cap stocks using yfinance.

Run this on your own machine (needs internet):
    pip install yfinance pandas
    python 01_fetch_data.py

It saves one CSV per stock into the data/ folder.
"""

import yfinance as yf
import pandas as pd
import os

# NSE (India) tickers need the ".NS" suffix for yfinance
TICKERS = {
    "TCS": "TCS.NS",
    "RELIANCE": "RELIANCE.NS",
    "INFOSYS": "INFY.NS",
    "HDFCBANK": "HDFCBANK.NS",
}

START_DATE = "2022-01-01"
END_DATE = "2026-08-30"

os.makedirs("data", exist_ok=True)

all_data = []

for name, ticker in TICKERS.items():
    print(f"Fetching {name} ({ticker}) ...")
    df = yf.download(ticker, start=START_DATE, end=END_DATE)

if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

    df.reset_index(inplace=True)
    df["Stock"] = name

    # Save individual CSV
    df.to_csv(f"data/{name}.csv", index=False)

    all_data.append(df)

# Also save one combined file — easier for the analysis step
combined = pd.concat(all_data, ignore_index=True)
combined.to_csv("data/all_stocks_combined.csv", index=False)

print("\nDone. Files saved in data/:")
print(" - TCS.csv, RELIANCE.csv, INFOSYS.csv, HDFCBANK.csv")
print(" - all_stocks_combined.csv")
