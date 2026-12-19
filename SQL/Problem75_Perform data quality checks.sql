CREATE OR REPLACE TEMP VIEW employees AS
SELECT * FROM VALUES
    (1, 'Anu',   50000, 'anu@gmail.com'),
    (2, 'Ravi',  -1000, 'ravi@gmail.com'),
    (CAST(NULL AS INT), 'Priya', 45000, 'priya@gmail.com'),
    (4, '',      30000, 'invalid_email'),
    (5, 'Kiran', 60000, 'kiran@gmail.com')
AS employees(id, name, salary, email);
SELECT
    id,
    name,
    salary,
    email,

    CASE
        WHEN id IS NULL THEN 'INVALID'
        WHEN name IS NULL OR TRIM(name) = '' THEN 'INVALID'
        WHEN salary IS NULL OR salary <= 0 THEN 'INVALID'
        WHEN email IS NULL OR NOT (email LIKE '%@%') THEN 'INVALID'
        ELSE 'VALID'
    END AS record_status

FROM employees;

WITH validated AS (
    SELECT
        CASE
            WHEN id IS NULL THEN 'INVALID'
            WHEN name IS NULL OR TRIM(name) = '' THEN 'INVALID'
            WHEN salary IS NULL OR salary <= 0 THEN 'INVALID'
            WHEN email IS NULL OR NOT (email LIKE '%@%') THEN 'INVALID'
            ELSE 'VALID'
        END AS record_status
    FROM employees
)

SELECT
    record_status,
    COUNT(*) AS total_records
FROM validated
GROUP BY record_status
ORDER BY record_status;
