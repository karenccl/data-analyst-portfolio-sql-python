-- high_value_customers.sql
-- Purpose: Identify high-value customers for the VIP program
--          (customers whose total purchases across all orders exceed $500).
-- Tables:  customers (customer_id, first_name, ...)
--          orders    (order_id, order_date, customer_id, total_price)

SELECT
    c.customer_id,
    c.first_name,
    SUM(o.total_price)  AS total_purchase_amount,  -- sum of all order totals per customer
    COUNT(o.order_id)   AS total_orders            -- number of orders per customer
FROM customers AS c
INNER JOIN orders AS o
    ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.first_name
HAVING SUM(o.total_price) > 500                    -- aggregate filter: only totals above $500
ORDER BY total_purchase_amount DESC;
