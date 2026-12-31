CREATE TABLE pay (salary INT);
INSERT INTO pay VALUES (30000), (50000), (40000), (90000), (60000);

WITH ranked AS (
    SELECT salary,
           ROW_NUMBER() OVER (ORDER BY salary) AS rn,
           COUNT(*) OVER () AS total
    FROM pay
)
SELECT AVG(salary) AS median_salary
FROM ranked
WHERE rn IN ((total + 1) / 2, (total + 2) / 2);
