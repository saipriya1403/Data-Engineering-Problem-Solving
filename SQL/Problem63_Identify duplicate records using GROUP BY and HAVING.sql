%sql
CREATE OR REPLACE TEMP VIEW customers AS
SELECT * FROM VALUES
    (101, 'Priya', 'priya@gmail.com'),
    (102, 'Arun', 'arun@gmail.com'),
    (103, 'Kiran', 'priya@gmail.com'),
    (104, 'Meena', 'meena@gmail.com'),
    (105, 'Ravi', 'arun@gmail.com'),
    (106, 'Divya', 'divya@gmail.com')
AS customers(customer_id, customer_name, email);


SELECT
    email,
    COUNT(*) AS occurrence_count
FROM customers
GROUP BY email
HAVING COUNT(*) > 1
ORDER BY occurrence_count DESC;


SELECT *
FROM customers
WHERE email IN (
    SELECT email
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1
)
ORDER BY email, customer_id;
