"""
Step 3: Exploratory visualizations using Matplotlib and Seaborn.
Saves PNG charts into the charts/ folder.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("charts", exist_ok=True)
sns.set_style("whitegrid")

df = pd.read_csv("data/clean_stocks.csv", parse_dates=["Date"])

# ---- Chart 1: Closing price trend per stock (Matplotlib) ----
plt.figure(figsize=(12, 6))
for stock in df["Stock"].unique():
    stock_df = df[df["Stock"] == stock]
    plt.plot(stock_df["Date"], stock_df["Close"], label=stock)
plt.title("Closing Price Trend (2022–2026)")
plt.xlabel("Date")
plt.ylabel("Close Price (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("charts/01_price_trend.png", dpi=120)
plt.close()

# ---- Chart 2: 20-day moving average vs close, for one stock (Matplotlib) ----
tcs = df[df["Stock"] == "TCS"]
plt.figure(figsize=(12, 6))
plt.plot(tcs["Date"], tcs["Close"], label="Close", alpha=0.6)
plt.plot(tcs["Date"], tcs["MA20"], label="20-Day Moving Average", linewidth=2)
plt.title("TCS: Close Price vs 20-Day Moving Average")
plt.xlabel("Date")
plt.ylabel("Price (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("charts/02_tcs_moving_average.png", dpi=120)
plt.close()

# ---- Chart 3: Distribution of daily returns per stock (Seaborn) ----
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x="Stock", y="Daily_Return")
plt.title("Distribution of Daily Returns by Stock")
plt.ylabel("Daily Return")
plt.tight_layout()
plt.savefig("charts/03_returns_boxplot.png", dpi=120)
plt.close()

# ---- Chart 4: Correlation heatmap of daily returns across stocks (Seaborn) ----
returns_pivot = df.pivot(index="Date", columns="Stock", values="Daily_Return")
corr = returns_pivot.corr()

plt.figure(figsize=(7, 6))
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation of Daily Returns Between Stocks")
plt.tight_layout()
plt.savefig("charts/04_correlation_heatmap.png", dpi=120)
plt.close()

# ---- Chart 5: Trading volume over time, faceted per stock (Seaborn) ----
g = sns.FacetGrid(df, col="Stock", col_wrap=2, height=3.5, sharey=False)
g.map_dataframe(sns.lineplot, x="Date", y="Volume")
g.set_titles("{col_name}")
g.fig.suptitle("Trading Volume Over Time", y=1.03)
g.savefig("charts/05_volume_facets.png", dpi=120)

print("Saved 5 charts to charts/")
