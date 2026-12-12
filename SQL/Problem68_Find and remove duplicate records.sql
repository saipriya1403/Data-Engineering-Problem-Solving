CREATE OR REPLACE TEMP VIEW orders AS
SELECT * FROM VALUES
    (101, '2026-12-01', 500),
    (102, '2026-12-02', 700),
    (101, '2026-12-05', 550),
    (103, '2026-12-03', 900),
    (102, '2026-12-06', 750)
AS orders(order_id, order_date, amount);


WITH ranked_orders AS (
    SELECT
        order_id,
        order_date,
        amount,
        ROW_NUMBER() OVER (
            PARTITION BY order_id
            ORDER BY order_date DESC
        ) AS rn
    FROM orders
)

SELECT
    order_id,
    order_date,
    amount
FROM ranked_orders
WHERE rn = 1
ORDER BY order_id;
