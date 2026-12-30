CREATE TABLE weather (day_no INT, temperature INT);
INSERT INTO weather VALUES (1, 30), (2, 33), (3, 31), (4, 35);

WITH previous AS (
    SELECT day_no, temperature,
           LAG(temperature) OVER (ORDER BY day_no) AS previous_temp
    FROM weather
)
SELECT day_no, temperature
FROM previous
WHERE temperature > previous_temp
ORDER BY day_no;
