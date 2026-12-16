CREATE OR REPLACE TEMP VIEW dim_customer AS
SELECT * FROM VALUES
    (1, 'Anu', 'Chennai'),
    (2, 'Ravi', 'Bangalore'),
    (3, 'Priya', 'Hyderabad')
AS dim_customer(customer_id, customer_name, city);

CREATE OR REPLACE TEMP VIEW dim_product AS
SELECT * FROM VALUES
    (101, 'Laptop', 'Electronics'),
    (102, 'Mouse', 'Accessories'),
    (103, 'Monitor', 'Electronics')
AS dim_product(product_id, product_name, category);

CREATE OR REPLACE TEMP VIEW fact_sales AS
SELECT * FROM VALUES
    (1001, 1, 101, 2, 50000),
    (1002, 2, 102, 3, 500),
    (1003, 1, 103, 1, 12000),
    (1004, 3, 101, 1, 50000),
    (1005, 2, 102, 2, 500)
AS fact_sales(order_id, customer_id, product_id, quantity, price);


SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    SUM(f.quantity * f.price) AS total_revenue

FROM fact_sales f

INNER JOIN dim_customer c
    ON f.customer_id = c.customer_id

GROUP BY
    c.customer_id,
    c.customer_name,
    c.city

ORDER BY total_revenue DESC;
