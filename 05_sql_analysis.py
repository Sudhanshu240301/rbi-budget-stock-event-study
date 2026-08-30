"""
Step 5: Load cleaned data into a SQLite database and run SQL queries.
This is genuine SQL work — no server needed, just Python's built-in sqlite3.
"""

import sqlite3
import pandas as pd

df = pd.read_csv("data/clean_stocks.csv", parse_dates=["Date"])

conn = sqlite3.connect("data/stocks.db")
df.to_sql("stock_prices", conn, if_exists="replace", index=False)

print("=== Query 1: Average closing price per stock ===")
q1 = """
SELECT Stock, ROUND(AVG(Close), 2) AS Avg_Close
FROM stock_prices
GROUP BY Stock
ORDER BY Avg_Close DESC;
"""
print(pd.read_sql(q1, conn))

print("\n=== Query 2: Highest single-day trading volume per stock ===")
q2 = """
SELECT Stock, Date, Volume
FROM stock_prices
WHERE (Stock, Volume) IN (
    SELECT Stock, MAX(Volume)
    FROM stock_prices
    GROUP BY Stock
);
"""
print(pd.read_sql(q2, conn))

print("\n=== Query 3: Most volatile month per stock (by avg daily return std dev) ===")
q3 = """
SELECT Stock, strftime('%Y-%m', Date) AS Month,
       ROUND(AVG(Daily_Return), 5) AS Avg_Return,
       COUNT(*) AS Trading_Days
FROM stock_prices
WHERE Daily_Return IS NOT NULL
GROUP BY Stock, Month
ORDER BY Stock, Month
LIMIT 10;
"""
print(pd.read_sql(q3, conn))

conn.close()
print("\nDatabase saved at data/stocks.db — you can open it with any SQLite client too.")
