# 01 · E-commerce SQL analysis

**Context:** An e-commerce business wants to find high-value customers for a VIP programme and fix a product-categorisation error in its catalogue.

## Data (`data/`)
| File | Rows | Columns |
|---|---|---|
| `customers.csv` | 500 | customer_id, first_name, last_name, address, email, phone_number |
| `orders.csv` | 503 | order_id, order_date, customer_id, total_price |
| `products.csv` | 2,000 | product_id, product_name, category, price, supplier_id |

## Queries (`sql/`)
**`high_value_customers.sql`**: customers whose total spend across all orders is above $500.
- `INNER JOIN` customers to orders on `customer_id`
- `SUM(total_price)` and `COUNT(order_id)` per customer
- `HAVING SUM(total_price) > 500` to filter on the aggregate, not individual rows

**`update_product_category.sql`**: re-categorise every product whose name contains "Desk" as *Office Supplies*.
- Wrapped in `START TRANSACTION … COMMIT` with a preview `SELECT` before and a verification `SELECT` after, so the change can be rolled back if anything looks wrong
- `WHERE product_name LIKE '%Desk%'` keeps the update targeted

## Results
- **445 customers** spent more than $500 and qualify for the VIP programme.
- **160 products** (Desk Mat, Desk Organizer, Standing Desk, Desk Lamp) moved to *Office Supplies*; no other rows were changed.

## How to run
Import the three CSVs into MySQL (Workbench → Table Data Import Wizard) or DB Browser for SQLite, then run the `.sql` files.
In MySQL, run `SET SQL_SAFE_UPDATES = 0;` first, because the update filters on a non-key column.
