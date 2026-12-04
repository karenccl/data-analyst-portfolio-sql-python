-- update_product_category.sql
-- Purpose: Fix a data-entry error by re-categorising all desk products
--          (any product whose product_name contains "Desk") as "Office Supplies".
-- Table:   products (product_id, product_name, category, price)

START TRANSACTION;

-- 1) Preview the rows that will be changed (run before the UPDATE)
SELECT product_id, product_name, category
FROM products
WHERE product_name LIKE '%Desk%';

-- 2) Targeted update: only products whose name contains "Desk"
UPDATE products
SET category = 'Office Supplies'
WHERE product_name LIKE '%Desk%';

-- 3) Verify: every "Desk" product is now "Office Supplies"
SELECT category, COUNT(*) AS n_products
FROM products
WHERE product_name LIKE '%Desk%'
GROUP BY category;

COMMIT;   -- use ROLLBACK; instead if the verification looks wrong
