%sql
CREATE OR REPLACE TEMP VIEW sales AS
SELECT * FROM VALUES
    (1, 'Laptop', 'Electronics', 50000),
    (2, 'Mobile', 'Electronics', 70000),
    (3, 'Tablet', 'Electronics', 30000),
    (4, 'Shirt', 'Clothing', 15000),
    (5, 'Jeans', 'Clothing', 25000),
    (6, 'Jacket', 'Clothing', 20000)
AS sales(sale_id, product, category, amount);


%sql
WITH product_sales AS (
    SELECT
        product,
        category,
        SUM(amount) AS total_sales
    FROM sales
    GROUP BY product, category
),
ranked_products AS (
    SELECT
        product,
        category,
        total_sales,
        ROW_NUMBER() OVER (
            PARTITION BY category
            ORDER BY total_sales DESC
        ) AS sales_rank
    FROM product_sales
)
SELECT
    product,
    category,
    total_sales
FROM ranked_products
WHERE sales_rank = 1
ORDER BY category;
