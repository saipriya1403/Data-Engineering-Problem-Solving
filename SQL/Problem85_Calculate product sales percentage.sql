CREATE TABLE product_sales (product VARCHAR(50), amount INT);

INSERT INTO product_sales VALUES
('Laptop', 400), ('Mouse', 300), ('Laptop', 200), ('Keyboard', 100);

SELECT product,
       SUM(amount) AS total_sales,
       ROUND(100.0 * SUM(amount) / SUM(SUM(amount)) OVER (), 2) AS percentage
FROM product_sales
GROUP BY product
ORDER BY total_sales DESC;
