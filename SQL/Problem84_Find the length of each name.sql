CREATE TABLE users (name VARCHAR(50));
INSERT INTO users VALUES ('Anu'), ('Priya');

SELECT name, LENGTH(name) AS name_length
FROM users;
