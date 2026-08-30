"""
Step 2: Clean the raw stock data.

- Load combined CSV
- Fix data types (Date column, numeric columns)
- Handle missing values (Volume) using forward-fill per stock
- Remove duplicate rows
- Sort properly by Stock and Date
- Save a clean version for analysis
"""

import pandas as pd
import numpy as np

df = pd.read_csv("data/all_stocks_combined.csv")

print("BEFORE CLEANING")
print(f"Shape: {df.shape}")
print(f"Missing values:\n{df.isnull().sum()}")
print(f"Duplicate rows: {df.duplicated().sum()}")

# 1. Fix data types
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
for col in ["Open", "High", "Low", "Close", "Volume"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=["Date", "Stock", "Close"])

# 2. Drop exact duplicate rows
df = df.drop_duplicates()

# 3. Sort so forward-fill works correctly per stock over time
df = df.sort_values(["Stock", "Date"]).reset_index(drop=True)

# 4. Handle missing Volume values: forward-fill within each stock's own series
#    (using the previous day's volume is a reasonable assumption for a missing reading)
df["Volume"] = df.groupby("Stock")["Volume"].ffill()

# In case the very first row of a stock is missing, back-fill as a fallback
df["Volume"] = df.groupby("Stock")["Volume"].bfill()

# 5. NumPy: compute daily returns (% change) per stock — used throughout the analysis
df["Daily_Return"] = df.groupby("Stock")["Close"].pct_change()

# 6. NumPy: compute a 20-day moving average and rolling volatility per stock
df["MA20"] = df.groupby("Stock")["Close"].transform(lambda x: x.rolling(20).mean())
df["Volatility20"] = df.groupby("Stock")["Daily_Return"].transform(lambda x: x.rolling(20).std())

print("\nAFTER CLEANING")
print(f"Shape: {df.shape}")
print(f"Missing values:\n{df.isnull().sum()}")
print(f"Duplicate rows: {df.duplicated().sum()}")

df.to_csv("data/clean_stocks.csv", index=False)
print("\nSaved cleaned data -> data/clean_stocks.csv")
