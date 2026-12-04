"""Histogram of score (bin width 10) for the student performance data."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJECT = Path(__file__).resolve().parent.parent
OUT = PROJECT / "outputs" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(PROJECT / "data" / "student_scores.csv")

lo = int(np.floor(df["score"].min() / 10) * 10)   # 40
hi = int(np.ceil(df["score"].max() / 10) * 10)    # 100 (a score of 100 falls in the last 90-100 bin)
bins = np.arange(lo, hi + 1, 10)

fig, ax = plt.subplots(figsize=(8, 5))
counts, edges, _ = ax.hist(df["score"], bins=bins, color="#4C72B0", edgecolor="white")
for c, l, r in zip(counts, edges[:-1], edges[1:]):
    ax.text((l + r) / 2, c + 5, f"{int(c)}", ha="center", fontsize=9)
ax.set_xticks(bins)
ax.set_xlabel("Score")
ax.set_ylabel("Frequency")
ax.set_title("Distribution of Student Final Exam Scores (bin width = 10, n = 1,000)")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(OUT / "score_histogram.png", dpi=150)
print(dict(zip(edges[:-1].astype(int), counts.astype(int))))
