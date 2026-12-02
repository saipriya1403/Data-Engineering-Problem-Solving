%sql
CREATE OR REPLACE TEMP VIEW employees AS
SELECT * FROM VALUES
    (1, 'Arun', 50000, NULL),
    (2, 'Priya', 70000, 1),
    (3, 'Rahul', 45000, 1),
    (4, 'Divya', 90000, NULL),
    (5, 'Kumar', 95000, 4)
AS employees(emp_id, emp_name, salary, manager_id);


SELECT
    e.emp_id,
    e.emp_name,
    e.salary,
    m.emp_name AS manager_name,
    m.salary AS manager_salary
FROM employees e
JOIN employees m
    ON e.manager_id = m.emp_id
WHERE e.salary > m.salary;
