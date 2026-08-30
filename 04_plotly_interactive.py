"""
Step 4: Interactive visualizations using Plotly.

Run on your own machine:
    pip install plotly
    python 04_plotly_interactive.py

This opens interactive HTML charts in your browser and also saves them
as standalone .html files you can open anytime or share.
"""

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

df = pd.read_csv("data/clean_stocks.csv", parse_dates=["Date"])

# ---- Interactive candlestick chart for one stock ----
tcs = df[df["Stock"] == "TCS"]

fig1 = go.Figure(data=[go.Candlestick(
    x=tcs["Date"],
    open=tcs["Open"],
    high=tcs["High"],
    low=tcs["Low"],
    close=tcs["Close"],
    name="TCS"
)])
fig1.update_layout(
    title="TCS Candlestick Chart",
    xaxis_title="Date",
    yaxis_title="Price (INR)",
    xaxis_rangeslider_visible=True
)
fig1.write_html("charts/tcs_candlestick.html")

# ---- Interactive multi-stock line chart with a range slider ----
fig2 = px.line(
    df, x="Date", y="Close", color="Stock",
    title="Interactive Closing Price Comparison"
)
fig2.update_xaxes(rangeslider_visible=True)
fig2.write_html("charts/interactive_price_comparison.html")

print("Saved interactive charts:")
print(" - charts/tcs_candlestick.html")
print(" - charts/interactive_price_comparison.html")
print("Open these files in a browser to interact with them.")
