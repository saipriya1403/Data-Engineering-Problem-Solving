CREATE TABLE store_cities (city VARCHAR(50));
CREATE TABLE warehouse_cities (city VARCHAR(50));

INSERT INTO store_cities VALUES ('Chennai'), ('Madurai');
INSERT INTO warehouse_cities VALUES ('Madurai'), ('Salem');

SELECT city FROM store_cities
UNION
SELECT city FROM warehouse_cities
ORDER BY city;
