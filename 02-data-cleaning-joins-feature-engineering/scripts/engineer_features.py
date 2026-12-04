"""
engineer_features.py
Derive new features from customer_transactions and save
customer_transactions_engineered.csv (all original columns preserved).

New columns
- days_since_signup : transaction_date - signup_date, in days
- amount_per_item   : transaction_amount / item_count
                      (item_count 0 or missing -> 0.0, so no division-by-zero / inf / null)
- is_high_value     : 1 if transaction_amount > 100 else 0
- payment_category  : card (credit/debit), digital (apple_pay, google_pay, paypal),
                      cash, other (venmo / anything not in the spec's groups)
"""
from pathlib import Path
import numpy as np
import pandas as pd

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data"
OUT = PROJECT / "outputs"
OUT.mkdir(exist_ok=True)

# 1) Load
df = pd.read_csv(DATA / "customer_transactions.csv")

# Make sure types are right
df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")
df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")
df["transaction_amount"] = pd.to_numeric(df["transaction_amount"], errors="coerce")
df["item_count"] = pd.to_numeric(df["item_count"], errors="coerce").astype("Int64")  # keep whole numbers, allow missing

# 2) days_since_signup: date difference in whole days
df["days_since_signup"] = (df["transaction_date"] - df["signup_date"]).dt.days

# 3) amount_per_item: only divide where item_count is a positive number
valid_items = (df["item_count"] > 0).fillna(False).astype(bool)
df["amount_per_item"] = np.where(
    valid_items,
    df["transaction_amount"] / df["item_count"].where(valid_items, 1).astype(float),  # avoid /0 entirely
    0.0,                                                                # 0 or missing item_count
)  # full precision (no rounding)

# 4) is_high_value: strictly greater than $100
df["is_high_value"] = (df["transaction_amount"] > 100).astype(int)

# 5) payment_category: consolidate payment methods
payment_map = {
    "credit_card": "card",
    "debit_card": "card",
    "apple_pay": "digital",
    "google_pay": "digital",
    "paypal": "digital",
    "venmo": "other",        # peer-to-peer app: not in the spec's groups
    "cash": "cash",
}
df["payment_category"] = (
    df["payment_method"].astype(str).str.strip().str.lower()
    .map(payment_map)
    .fillna("other")   # any unexpected method is labelled rather than left null
)

# 6) Keep dates in the original YYYY-MM-DD format and save
df["signup_date"] = df["signup_date"].dt.strftime("%Y-%m-%d")
df["transaction_date"] = df["transaction_date"].dt.strftime("%Y-%m-%d")
df.to_csv(OUT / "customer_transactions_engineered.csv", index=False)

# Quick checks
print(df.shape)
print("item_count 0 or missing:", (~valid_items).sum())
print("negative days_since_signup:", (df["days_since_signup"] < 0).sum())
print(df["payment_category"].value_counts().to_dict())
print("high-value transactions:", df["is_high_value"].sum())
print("Saved customer_transactions_engineered.csv")
