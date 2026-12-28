CREATE TABLE cart (item VARCHAR(50), price INT, quantity INT);
INSERT INTO cart VALUES ('Pen', 10, 5), ('Book', 80, 2);

SELECT item, price * quantity AS total_price
FROM cart;
