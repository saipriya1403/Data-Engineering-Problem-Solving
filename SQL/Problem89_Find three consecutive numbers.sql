CREATE TABLE logs (id INT, num INT);

INSERT INTO logs VALUES
(1, 5), (2, 5), (3, 5), (4, 8), (5, 5), (6, 8);

WITH previous AS (
    SELECT num,
           LAG(num, 1) OVER (ORDER BY id) AS prev1,
           LAG(num, 2) OVER (ORDER BY id) AS prev2
    FROM logs
)
SELECT DISTINCT num
FROM previous
WHERE num = prev1 AND num = prev2;
