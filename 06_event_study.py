"""
Step 6: EVENT STUDY — How do IT stocks vs Banking stocks react to
RBI Monetary Policy (repo rate) decisions and Union Budget announcements?

This is the core, distinctive analysis of the project: instead of just
plotting price trends, we measure and compare stock reaction in a fixed
window of trading days around specific known macro events.

IMPORTANT: The RBI_MPC_DATES below are a working list. Verify and finalize
them against the official RBI Monetary Policy calendar before your final
submission: https://www.rbi.org.in/scripts/annualpolicy.aspx
(RBI announces the decision on the last day of each 3-day MPC meeting.)

Union Budget dates are confirmed: Feb 1 each year, except 2024 when the
interim budget was Feb 1 and the full budget (post-election) was July 23.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_stocks.csv", parse_dates=["Date"])

# ---- Event dates ----
# TODO: verify/replace with confirmed dates from rbi.org.in before final use
RBI_MPC_DATES = [
    "2022-02-10", "2022-04-08", "2022-06-08", "2022-08-05", "2022-09-30", "2022-12-07",
    "2023-02-08", "2023-04-06", "2023-06-08", "2023-08-10", "2023-10-06", "2023-12-08",
    "2024-02-08", "2024-04-05", "2024-06-07", "2024-08-08", "2024-10-09", "2024-12-06",
    "2025-02-07", "2025-04-09", "2025-06-06", "2025-08-06",
]

BUDGET_DATES = [
    "2022-02-01", "2023-02-01", "2024-02-01", "2024-07-23", "2025-02-01", "2026-02-01",
]

EVENTS = (
    [(d, "RBI_MPC") for d in RBI_MPC_DATES] +
    [(d, "Union_Budget") for d in BUDGET_DATES]
)

WINDOW = 5  # trading days before/after event

# ---- Stock groups ----
GROUPS = {
    "IT": ["TCS", "INFOSYS"],
    "Banking": ["HDFCBANK"],
    "Energy_Conglomerate": ["RELIANCE"],
}

def get_group(stock):
    for g, members in GROUPS.items():
        if stock in members:
            return g
    return "Other"

df["Group"] = df["Stock"].apply(get_group)

# ---- Build event-window return series ----
# For each event and each stock, find cumulative return from -WINDOW to +WINDOW
# trading days relative to the event date (using trading-day index, not calendar days).

results = []

for stock in df["Stock"].unique():
    stock_df = df[df["Stock"] == stock].sort_values("Date").reset_index(drop=True)
    dates_index = stock_df["Date"]

    for event_date_str, event_type in EVENTS:
        event_date = pd.Timestamp(event_date_str)

        # find nearest trading day at/after the event date
        pos_candidates = stock_df.index[stock_df["Date"] >= event_date]
        if len(pos_candidates) == 0:
            continue
        center = pos_candidates[0]

        start = center - WINDOW
        end = center + WINDOW
        if start < 0 or end >= len(stock_df):
            continue  # not enough data on either side

        window_df = stock_df.iloc[start:end + 1].copy()
        window_df["Event_Day_Offset"] = range(-WINDOW, WINDOW + 1)

        # cumulative return within window, rebased to 0 at event day
        base_price = stock_df.iloc[center]["Close"]
        window_df["Cumulative_Return_From_Event"] = (window_df["Close"] / base_price) - 1

        for _, row in window_df.iterrows():
            results.append({
                "Stock": stock,
                "Group": get_group(stock),
                "Event_Type": event_type,
                "Event_Date": event_date,
                "Offset": row["Event_Day_Offset"],
                "Cumulative_Return": row["Cumulative_Return_From_Event"],
            })

event_study_df = pd.DataFrame(results)
event_study_df.to_csv("data/event_study_results.csv", index=False)
print(f"Event study rows: {len(event_study_df)}")
print(f"Events matched: {event_study_df.groupby('Event_Type')['Event_Date'].nunique().to_dict()}")

# ---- Aggregate: average cumulative return by Group, Event_Type, Offset ----
agg = event_study_df.groupby(["Group", "Event_Type", "Offset"])["Cumulative_Return"].mean().reset_index()

# ---- Visualization: average reaction curve, IT vs Banking, for each event type ----
fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)

for ax, event_type in zip(axes, ["RBI_MPC", "Union_Budget"]):
    subset = agg[agg["Event_Type"] == event_type]
    for group in ["IT", "Banking", "Energy_Conglomerate"]:
        g = subset[subset["Group"] == group].sort_values("Offset")
        ax.plot(g["Offset"], g["Cumulative_Return"] * 100, marker="o", label=group)
    ax.axvline(0, color="gray", linestyle="--", linewidth=1)
    ax.axhline(0, color="gray", linewidth=0.8)
    ax.set_title(f"Avg. Reaction: {event_type.replace('_', ' ')}")
    ax.set_xlabel("Trading Days Relative to Event (0 = event day)")

axes[0].set_ylabel("Avg. Cumulative Return (%)")
axes[0].legend()
plt.tight_layout()
plt.savefig("charts/06_event_study_reaction.png", dpi=120)
plt.close()

print("\nSaved: charts/06_event_study_reaction.png")

# ---- Summary table: average abs move in +/-5 day window per group/event ----
summary = (
    event_study_df[event_study_df["Offset"].isin([-5, 5])]
    .pivot_table(index=["Group", "Event_Type"], columns="Offset", values="Cumulative_Return", aggfunc="mean")
)
summary["Net_Move_Pct"] = (summary[5] - summary[-5]) * 100
print("\n=== Net average move from -5 to +5 trading days around each event type ===")
print(summary[["Net_Move_Pct"]].round(2))
