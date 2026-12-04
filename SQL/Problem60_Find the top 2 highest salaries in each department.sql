%sql
CREATE OR REPLACE TEMP VIEW employees AS
SELECT * FROM VALUES
    (101, 'Priya', 'IT', 60000),
    (102, 'Arun', 'IT', 80000),
    (103, 'Kiran', 'IT', 75000),
    (104, 'Meena', 'HR', 50000),
    (105, 'Ravi', 'HR', 65000),
    (106, 'Divya', 'HR', 65000)
AS employees(emp_id, emp_name, department, salary);


WITH ranked_employees AS (
    SELECT
        emp_id,
        emp_name,
        department,
        salary,
        DENSE_RANK() OVER (
            PARTITION BY department
            ORDER BY salary DESC
        ) AS salary_rank
    FROM employees
)
SELECT
    emp_id,
    emp_name,
    department,
    salary,
    salary_rank
FROM ranked_employees
WHERE salary_rank <= 2
ORDER BY department, salary DESC;
