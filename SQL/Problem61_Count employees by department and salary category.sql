%sql
CREATE OR REPLACE TEMP VIEW employees AS
SELECT * FROM VALUES
    (101, 'Priya', 'IT', 75000),
    (102, 'Arun', 'IT', 45000),
    (103, 'Kiran', 'IT', 65000),
    (104, 'Meena', 'HR', 50000),
    (105, 'Ravi', 'HR', 70000),
    (106, 'Divya', 'HR', 40000),
    (107, 'John', 'Finance', 80000)
AS employees(emp_id, emp_name, department, salary);


SELECT
    department,
    COUNT(*) AS total_employees,

    SUM(
        CASE
            WHEN salary >= 60000 THEN 1
            ELSE 0
        END
    ) AS high_salary_count,

    SUM(
        CASE
            WHEN salary < 60000 THEN 1
            ELSE 0
        END
    ) AS low_salary_count

FROM employees
GROUP BY department
ORDER BY department;
