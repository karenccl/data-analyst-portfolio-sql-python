"""Premium subscriber % by region vs. a 60% target (user_demographics.csv)."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data"
OUT = PROJECT / "outputs"
OUT.mkdir(exist_ok=True)
TARGET = 60

df = pd.read_csv(DATA / "user_demographics.csv")
df["region"] = df["region"].str.strip()
df["is_premium"] = df["subscription_tier"].str.strip().eq("Premium")

summary = (df.groupby("region")
             .agg(premium_users=("is_premium", "sum"), total_users=("is_premium", "size"))
             .assign(premium_pct=lambda t: t["premium_users"] / t["total_users"] * 100)
             .sort_values("premium_pct", ascending=False))
summary.round(1).to_csv(OUT / "premium_pct_by_region.csv")
print(summary.round(1))

above = summary.index[summary["premium_pct"] >= TARGET].tolist()
below = summary.index[summary["premium_pct"] < TARGET].tolist()
colors = ["#2E7D5B" if p >= TARGET else "#C44E52" for p in summary["premium_pct"]]

fig, ax = plt.subplots(figsize=(8.5, 5.5))
bars = ax.bar(summary.index, summary["premium_pct"], color=colors, width=0.6)
ax.axhline(TARGET, color="#333333", linestyle="--", linewidth=1.8)
ax.text(len(summary) - 0.6, TARGET + 1.5, f"{TARGET}% target", ha="right", fontsize=10, color="#333333")

for bar, (_, row) in zip(bars, summary.iterrows()):
    # value label above the bar, unless that would collide with the target line
    label = f"{row.premium_pct:.1f}%\n({int(row.premium_users)}/{int(row.total_users)})"
    x = bar.get_x() + bar.get_width() / 2
    h = bar.get_height()
    if TARGET - 10 < h < TARGET:          # just under the target: put label inside the bar
        ax.text(x, h - 1.5, label, ha="center", va="top", fontsize=10, color="white", fontweight="bold")
    else:
        ax.text(x, h + 1.5, label, ha="center", va="bottom", fontsize=10)

ax.set_ylim(0, 100)
ax.set_ylabel("Premium subscribers (% of users in region)")
ax.set_xlabel("Region")
ax.set_title(f"{' and '.join(above)} beat the {TARGET}% Premium target; "
             f"{' and '.join(below)} fall short", fontsize=13, pad=12)
ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(decimals=0))
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(OUT / "premium_pct_by_region_vs_target.png", dpi=150)
