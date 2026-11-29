%sql
CREATE OR REPLACE TEMP VIEW orders AS
SELECT * FROM VALUES
    (101, 1, DATE'2026-01-05', 2000),
    (102, 1, DATE'2026-01-10', 3500),
    (103, 2, DATE'2026-01-03', 1500),
    (104, 2, DATE'2026-01-15', 4000),
    (105, 3, DATE'2026-01-08', 2500)
AS orders(order_id, customer_id, order_date, amount);


SELECT
    order_id,
    customer_id,
    order_date,
    amount
FROM (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY customer_id
            ORDER BY order_date DESC, order_id DESC
        ) AS rn
    FROM orders
) AS ranked_orders
WHERE rn = 1;
