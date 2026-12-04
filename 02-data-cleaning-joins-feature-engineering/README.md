# 02 · Data cleaning, joins & feature engineering

**Context:** A multi-region retailer needs (a) one analysis-ready table built from three separate sources and (b) model-ready features derived from raw customer transactions.

## Part A: Master table from three sources
`scripts/build_master_dataset.py`

```
sales_data (150 rows)  LEFT JOIN product_info      ON Product_ID
                       LEFT JOIN shipping_details  ON Order_ID
```
- Standardises key column names (`ProductID` / `product_id` → `Product_ID`) and trims key values
- `validate="many_to_one"` guards against duplicate keys inflating the row count
- Asserts that no sales rows are lost and every source column is present

**Result:** `outputs/master_dataset.csv`, 150 rows × 13 columns. The left join surfaced two data gaps an inner join would have hidden:
- 8 sales rows reference products (P019, P020) missing from the product table
- 23 orders have no shipping record

## Part B: Feature engineering
`scripts/engineer_features.py` → `outputs/customer_transactions_engineered.csv` (200 rows)

| Feature | Logic |
|---|---|
| `days_since_signup` | `transaction_date − signup_date` in days |
| `amount_per_item` | `transaction_amount / item_count`; set to 0 when item_count is 0 or missing (11 rows), so there is no division by zero |
| `is_high_value` | 1 if `transaction_amount > 100`, else 0 (23 transactions) |
| `payment_category` | credit/debit → card; apple_pay, google_pay, paypal → digital; cash → cash; anything else (venmo) → other |

## How to run
```bash
python scripts/build_master_dataset.py
python scripts/engineer_features.py
```
