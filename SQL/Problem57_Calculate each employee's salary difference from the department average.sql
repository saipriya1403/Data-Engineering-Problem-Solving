%sql
CREATE OR REPLACE TEMP VIEW employees AS
SELECT * FROM VALUES
    (1, 'Arun', 'IT', 60000),
    (2, 'Priya', 'IT', 80000),
    (3, 'Rahul', 'IT', 70000),
    (4, 'Divya', 'HR', 40000),
    (5, 'Kumar', 'HR', 60000)
AS employees(emp_id, emp_name, department, salary);


SELECT
    emp_id,
    emp_name,
    department,
    salary,
    AVG(salary) OVER (
        PARTITION BY department
    ) AS dept_avg_salary,
    salary - AVG(salary) OVER (
        PARTITION BY department
    ) AS salary_difference
FROM employees;
