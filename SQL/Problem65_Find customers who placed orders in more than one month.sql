%sql
CREATE OR REPLACE TEMP VIEW orders AS
SELECT * FROM VALUES
    (1, 101, '2026-01-05', 1000),
    (2, 101, '2026-01-20', 1500),
    (3, 101, '2026-02-10', 2000),
    (4, 102, '2026-01-15', 500),
    (5, 103, '2026-03-01', 3000),
    (6, 103, '2026-04-10', 2500),
    (7, 104, '2026-02-12', 1200)
AS orders(order_id, customer_id, order_date, amount);


SELECT
    customer_id,
    COUNT(DISTINCT DATE_FORMAT(
        CAST(order_date AS DATE),
        'yyyy-MM'
    )) AS active_months
FROM orders
GROUP BY customer_id
HAVING COUNT(DISTINCT DATE_FORMAT(
    CAST(order_date AS DATE),
    'yyyy-MM'
)) >= 2
ORDER BY customer_id;
