CREATE OR REPLACE TABLE target_employees AS
SELECT * FROM VALUES
    (101, 'Anu', 50000),
    (102, 'Ravi', 45000)
AS t(emp_id, name, salary);

CREATE OR REPLACE TEMP VIEW source_employees AS
SELECT * FROM VALUES
    (101, 'Anu', 55000),
    (102, 'Ravi', 45000),
    (103, 'Priya', 65000)
AS s(emp_id, name, salary);

MERGE INTO target_employees AS t
USING source_employees AS s
ON t.emp_id = s.emp_id

WHEN MATCHED AND (
    NOT (t.name <=> s.name)
    OR NOT (t.salary <=> s.salary)
)
THEN UPDATE SET
    t.name = s.name,
    t.salary = s.salary

WHEN NOT MATCHED
THEN INSERT (
    emp_id,
    name,
    salary
)
VALUES (
    s.emp_id,
    s.name,
    s.salary
);

SELECT *
FROM target_employees
ORDER BY emp_id;


