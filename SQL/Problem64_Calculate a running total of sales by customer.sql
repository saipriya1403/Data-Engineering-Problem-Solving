%sql
CREATE OR REPLACE TEMP VIEW orders AS
SELECT * FROM VALUES
    (101, '2026-01-01', 1000),
    (101, '2026-01-05', 1500),
    (101, '2026-01-10', 500),
    (102, '2026-01-02', 2000),
    (102, '2026-01-08', 1000)
AS orders(customer_id, order_date, amount);


%sql
SELECT
    customer_id,
    order_date,
    amount,
    SUM(amount) OVER (
        PARTITION BY customer_id
        ORDER BY order_date
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS running_total
FROM orders
ORDER BY customer_id, order_date;
