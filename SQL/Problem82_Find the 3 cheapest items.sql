CREATE TABLE items (name VARCHAR(50), price INT);

INSERT INTO items VALUES
('Pen', 10), ('Bag', 500), ('Book', 80), ('Bottle', 150);

SELECT name, price
FROM items
ORDER BY price
LIMIT 3;
