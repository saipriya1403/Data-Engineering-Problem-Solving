CREATE OR REPLACE TEMP VIEW employees AS
SELECT * FROM VALUES
    (1, 'Anu', 20000),
    (2, 'Ravi', 30000),
    (3, 'Priya', 45000),
    (4, 'Kiran', 40000),
    (5, 'Amit', 25000)
AS employees(emp_id, name, salary);



SELECT *
FROM employees
WHERE salary BETWEEN 25000 AND 40000;
