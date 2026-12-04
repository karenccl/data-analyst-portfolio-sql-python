"""Pearson r and scatter plot: hours_studied (x) vs score (y)."""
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

r = df["hours_studied"].corr(df["score"])           # Pearson by default
print(f"Pearson r = {r:.4f}  (rounded: {r:.1f})")

slope, intercept = np.polyfit(df["hours_studied"], df["score"], 1)
xs = np.linspace(df["hours_studied"].min(), df["hours_studied"].max(), 100)

fig, ax = plt.subplots(figsize=(8, 5.5))
ax.scatter(df["hours_studied"], df["score"], s=14, alpha=0.5, color="#4C72B0", edgecolor="none")
ax.plot(xs, slope * xs + intercept, color="#C44E52", linewidth=2, label=f"Linear fit (r = {r:.2f})")
ax.set_xlabel("Weekly study hours")
ax.set_ylabel("Final exam score (out of 100)")
ax.set_title("Final Exam Score vs. Weekly Study Hours (n = 1,000)")
ax.legend(frameon=False, loc="lower right")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(OUT / "scatter_hours_studied_vs_score.png", dpi=150)
