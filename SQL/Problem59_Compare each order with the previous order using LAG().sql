%sql
CREATE OR REPLACE TEMP VIEW orders AS
SELECT * FROM VALUES
    (101, '2026-01-01', 1000),
    (101, '2026-01-05', 1500),
    (101, '2026-01-10', 1200),
    (102, '2026-01-02', 2000),
    (102, '2026-01-08', 2500)
AS orders(customer_id, order_date, amount);


SELECT
    customer_id,
    order_date,
    amount,
    LAG(amount) OVER (
        PARTITION BY customer_id
        ORDER BY order_date
    ) AS previous_amount,
    amount - LAG(amount) OVER (
        PARTITION BY customer_id
        ORDER BY order_date
    ) AS amount_difference
FROM orders
ORDER BY customer_id, order_date;
