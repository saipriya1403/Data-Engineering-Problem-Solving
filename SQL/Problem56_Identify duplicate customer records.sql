%sql
CREATE OR REPLACE TEMP VIEW customers AS
SELECT * FROM VALUES
    (1, 'Arun', 'arun@gmail.com'),
    (2, 'Priya', 'priya@gmail.com'),
    (3, 'Rahul', 'arun@gmail.com'),
    (4, 'Divya', 'divya@gmail.com'),
    (5, 'Kumar', 'priya@gmail.com')
AS customers(customer_id, customer_name, email);


SELECT
    email,
    COUNT(*) AS duplicate_count
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;
