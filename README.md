# Sector Reaction to Macro Events: IT vs Banking Stocks

An **event study** on Indian large-cap stocks — **TCS, Reliance, Infosys, and HDFC Bank** — examining
whether IT stocks (export-driven) react differently than Banking stocks (rate-sensitive) around
two recurring macro events: **RBI Monetary Policy Committee decisions** and the **Union Budget**.

This goes beyond a standard "plot the price trend" EDA project by using an event-study methodology:
measuring cumulative return in a fixed trading-day window around specific real-world event dates,
then comparing the average reaction curve across sector groups.

## Tools Used
- **Python** — core scripting
- **Pandas / NumPy** — data cleaning, missing value handling, feature engineering (returns, moving averages, rolling volatility)
- **Matplotlib / Seaborn** — static visualizations (price trends, distributions, correlation heatmap, volume facets)
- **Plotly** — interactive candlestick chart and interactive price comparison
- **SQL (SQLite)** — loading cleaned data into a database and querying it directly
- **Jupyter Notebook** — full workflow documented end-to-end

## Project Structure
```
stock_project/
├── 01_fetch_data.py           # Pulls live data via yfinance
├── 02_clean_data.py           # Cleans data, engineers features
├── 03_visualize.py            # Matplotlib/Seaborn charts
├── 04_plotly_interactive.py   # Interactive Plotly charts
├── 05_sql_analysis.py         # SQLite queries
├── 06_event_study.py          # Event study: RBI/Budget reaction by sector
├── Stock_Event_Study.ipynb    # Full notebook walkthrough
├── data/                      # Raw + cleaned CSVs, SQLite DB
├── charts/                    # Saved chart images/HTML
└── README.md
```

## How to Run
```bash
pip install yfinance pandas numpy matplotlib seaborn plotly

python 01_fetch_data.py          # fetch live data
python 02_clean_data.py          # clean + engineer features
python 03_visualize.py           # generate static charts
python 04_plotly_interactive.py  # generate interactive charts
python 05_sql_analysis.py        # run SQL queries
python 06_event_study.py         # run the event study (core analysis)
```

> **Before your final run:** verify the RBI MPC dates in `06_event_study.py` against the
> official RBI Monetary Policy calendar (https://www.rbi.org.in/scripts/annualpolicy.aspx),
> since some dates in the working list are approximate.

## Key Steps
1. **Data Collection** — historical OHLCV data fetched via `yfinance` for four NSE-listed stocks.
2. **Data Cleaning** — handled missing values with forward/backward fill, removed duplicate rows, corrected data types.
3. **Feature Engineering** — daily returns, 20-day moving average, 20-day rolling volatility (NumPy/Pandas).
4. **Exploratory Visualization** — price trends, moving average overlay, return distributions, correlation heatmap, volume patterns.
5. **Interactive Visualization** — candlestick chart and interactive comparison chart with Plotly.
6. **SQL Analysis** — loaded cleaned data into SQLite and answered business questions (average price, peak volume day, monthly return patterns) with SQL queries.
7. **Event Study** — measured cumulative stock return in a ±5 trading day window around RBI MPC decisions and Union Budget dates, then compared the average reaction curve for IT vs Banking vs Energy/Conglomerate stocks.

## Sample Output
See `charts/` for saved static visualizations and `Stock_Event_Study.ipynb` for the complete walkthrough.
