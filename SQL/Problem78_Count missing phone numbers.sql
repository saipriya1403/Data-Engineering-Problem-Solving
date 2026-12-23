CREATE TABLE contacts (id INT, name VARCHAR(50), phone VARCHAR(15));

INSERT INTO contacts VALUES
(1, 'Anu', '9000000001'),
(2, 'Ravi', NULL),
(3, 'Priya', '9000000003'),
(4, 'Kiran', NULL);

SELECT COUNT(*) - COUNT(phone) AS missing_phones
FROM contacts;
