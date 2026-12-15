CREATE OR REPLACE TEMP VIEW sales AS
SELECT * FROM VALUES
    (101, 'Laptop', 2, 50000),
    (102, 'Mouse', 3, 500),
    (103, 'Laptop', 1, 50000),
    (104, 'Monitor', 2, 12000),
    (105, 'Mouse', 2, 500)
AS sales(order_id, product, quantity, price);

SELECT
    product,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_quantity,
    SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC;
