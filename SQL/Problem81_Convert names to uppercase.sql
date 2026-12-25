CREATE TABLE people (id INT, name VARCHAR(50));

INSERT INTO people VALUES (1, 'anu'), (2, 'ravi');

SELECT id, UPPER(name) AS upper_name
FROM people
ORDER BY id;
