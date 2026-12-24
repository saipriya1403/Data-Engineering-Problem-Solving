CREATE TABLE staff (id INT, name VARCHAR(50));

INSERT INTO staff VALUES
(1, 'Anu'), (2, 'Ravi'), (3, 'Priya'), (4, 'Kiran');

SELECT id, name
FROM staff
WHERE MOD(id, 2) = 0
ORDER BY id;
