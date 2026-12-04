"""
clean_actual_vs_profit.py
Validate and clean the fitness-equipment sales data.

1) Profile the raw profit column: mean, median, number of missing values
   -> outputs/profit_summary.csv
2) Remove duplicates on (state, date, product), keeping the first record of each combination.
3) Fill missing profit and target_profit with each column's median
   (medians from the original data: profit 1002.5, target_profit 998.5).
4) Keep all original columns -> outputs/actual_vs_profit_cleaned.csv
"""
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parent.parent
OUT = PROJECT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(PROJECT / "data" / "actual_vs_profit.csv")
original_cols = list(df.columns)
n_before = len(df)

# 1) Profile raw profit column
summary = pd.DataFrame({
    "metric": ["mean", "median", "N_missing"],
    "value": [round(df["profit"].mean(), 2), df["profit"].median(), int(df["profit"].isna().sum())],
})
summary.to_csv(OUT / "profit_summary.csv", index=False, float_format="%g")

# Medians of the original columns (NaN ignored)
medians = {col: df[col].median() for col in ["profit", "target_profit"]}

# 2) De-duplicate on state + date + product (keep first occurrence)
df = df.drop_duplicates(subset=["state", "date", "product"], keep="first")

# 3) Median imputation
df = df.fillna(value=medians)

# 4) Preserve original columns and save
df = df[original_cols]
df.to_csv(OUT / "actual_vs_profit_cleaned.csv", index=False, float_format="%g")

print(summary.to_string(index=False))
print(f"rows before: {n_before}  after: {len(df)}  removed: {n_before - len(df)}")
print("medians used:", medians)
print("remaining missing:", df.isna().sum().to_dict())
print("remaining duplicate combos:", df.duplicated(subset=["state", "date", "product"]).sum())
