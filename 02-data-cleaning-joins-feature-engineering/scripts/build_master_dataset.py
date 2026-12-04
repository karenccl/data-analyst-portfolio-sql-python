"""
build_master_dataset.py
Combine sales, product, and shipping data into one analysis-ready master table.

Join logic (sales_data is the primary table, so no sales rows are lost):
    sales_data  LEFT JOIN product_info      ON Product_ID
                LEFT JOIN shipping_details  ON Order_ID
Output: master_dataset.csv
"""
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data"
OUT = PROJECT / "outputs"
OUT.mkdir(exist_ok=True)

# 1) Load the three source files
sales = pd.read_csv(DATA / "sales_data.csv")
products = pd.read_csv(DATA / "product_info.csv")
shipping = pd.read_csv(DATA / "shipping_details.csv")

# 2) Standardise key column names (e.g. ProductID / product_id -> Product_ID)
def standardise_keys(df):
    rename = {}
    for col in df.columns:
        key = col.strip().lower().replace("_", "").replace(" ", "")
        if key == "productid":
            rename[col] = "Product_ID"
        elif key == "orderid":
            rename[col] = "Order_ID"
    return df.rename(columns=rename)

sales, products, shipping = (standardise_keys(d) for d in (sales, products, shipping))

# Clean key values (strip stray spaces) so matches are not missed
for df, keys in [(sales, ["Product_ID", "Order_ID"]),
                 (products, ["Product_ID"]),
                 (shipping, ["Order_ID"])]:
    for k in keys:
        df[k] = df[k].astype(str).str.strip()

# 3) Left-join sales -> products on Product_ID
master = sales.merge(products, on="Product_ID", how="left", validate="many_to_one")

# 4) Left-join the result -> shipping on Order_ID
master = master.merge(shipping, on="Order_ID", how="left", validate="many_to_one")

# 5) Sanity checks
assert len(master) >= len(sales), "Left join lost sales rows!"
expected_cols = set(sales.columns) | set(products.columns) | set(shipping.columns)
assert expected_cols.issubset(master.columns), "Some source columns are missing!"

print(f"sales_data rows:    {len(sales)}")
print(f"master_dataset rows: {len(master)}  |  columns: {master.shape[1]}")
print(f"Sales rows with no product match:  {master['Product_Name'].isna().sum()}")
print(f"Sales rows with no shipping match: {master['Shipping_Status'].isna().sum()}")

# 6) Save
master.to_csv(OUT / "master_dataset.csv", index=False)
print("Saved master_dataset.csv")
