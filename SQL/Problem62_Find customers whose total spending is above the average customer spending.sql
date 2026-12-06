%sql
CREATE OR REPLACE TEMP VIEW orders AS
SELECT * FROM VALUES
    (1, 101, 1000),
    (2, 101, 2000),
    (3, 102, 1500),
    (4, 102, 500),
    (5, 103, 4000),
    (6, 104, 1000)
AS orders(order_id, customer_id, amount);


WITH customer_spending AS (
    SELECT
        customer_id,
        SUM(amount) AS total_spending
    FROM orders
    GROUP BY customer_id
)
SELECT
    customer_id,
    total_spending
FROM customer_spending
WHERE total_spending > (
    SELECT AVG(total_spending)
    FROM customer_spending
)
ORDER BY total_spending DESC;
