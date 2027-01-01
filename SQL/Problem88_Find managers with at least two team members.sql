CREATE TABLE team (id INT, name VARCHAR(50), manager_id INT);

INSERT INTO team VALUES
(1, 'Meena', NULL), (2, 'Arun', 1), (3, 'Divya', 1),
(4, 'Karthik', 2), (5, 'Sneha', 2), (6, 'Vijay', 3);

SELECT m.name AS manager, COUNT(*) AS team_size
FROM team e
JOIN team m ON e.manager_id = m.id
GROUP BY m.id, m.name
HAVING COUNT(*) >= 2
ORDER BY m.id;
