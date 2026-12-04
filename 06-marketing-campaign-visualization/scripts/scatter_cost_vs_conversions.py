"""Scatter plot: Total_Cost (x) vs Conversions (y), one point per campaign."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data"
OUT = PROJECT / "outputs"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA / "marketing_data.csv")      # 180 rows = 180 campaigns, no aggregation

r = df["Total_Cost"].corr(df["Conversions"])
slope, intercept = np.polyfit(df["Total_Cost"], df["Conversions"], 1)
xs = np.linspace(0, df["Total_Cost"].max() * 1.02, 100)

fig, ax = plt.subplots(figsize=(9, 5.8))
ax.scatter(df["Total_Cost"], df["Conversions"], s=28, alpha=0.65, color="#3B6EA8", edgecolor="none",
           label=f"Campaign (n = {len(df)})")
ax.plot(xs, slope * xs + intercept, color="#D1495B", linewidth=2,
        label=f"Trend: ~{slope * 1000:.0f} more conversions per $1,000 (r = {r:.2f})")

ax.set_title("Campaigns with higher ad spend tend to drive more conversions", fontsize=14, pad=12, loc="left")
ax.set_xlabel("Total ad spend per campaign (USD)")
ax.set_ylabel("Conversions per campaign")
ax.xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
ax.set_xlim(left=0)
ax.set_ylim(bottom=0)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig(OUT / "scatter_cost_vs_conversions.png", dpi=150)
print(f"r = {r:.3f}, slope = {slope:.4f} conversions per $")
