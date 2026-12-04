# 03 · Data quality validation

**Context:** Fitness-equipment sales data (757 rows across U.S. states) has to be checked and cleaned before it feeds an executive dashboard.

## Checks
| Issue | Finding |
|---|---|
| Missing values | 9 missing `profit`, 3 missing `target_profit` |
| Duplicate `state + date + product` keys | 9 extra rows (6 are exact copies apart from `row_id`) |
| Formatting | Dates stored as `DD/MM/YYYY` strings, so they need parsing before any date filtering |

Duplicate check in SQL:
```sql
SELECT state, date, product, COUNT(*)
FROM sales_data
GROUP BY state, date, product
HAVING COUNT(*) > 1;
```

## Cleaning (`scripts/clean_actual_vs_profit.py`)
1. Profile raw `profit` → `outputs/profit_summary.csv` (mean 1006.19, median 1002.5, 9 missing)
2. Drop duplicate `state + date + product` rows, keeping the first occurrence
3. Fill missing `profit` / `target_profit` with the column median (1002.5 / 998.5)

**Result:** `outputs/actual_vs_profit_cleaned.csv`, 748 rows, no duplicate keys, no missing values, all original columns kept.

## How to run
```bash
python scripts/clean_actual_vs_profit.py
```
