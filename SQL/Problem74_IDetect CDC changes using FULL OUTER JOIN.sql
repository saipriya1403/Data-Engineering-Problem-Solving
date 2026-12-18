--Step 1: Create target and source tables

CREATE OR REPLACE TEMP VIEW target_customers AS
SELECT * FROM VALUES
    (1, 'Anu', 'Chennai'),
    (2, 'Ravi', 'Hyderabad'),
    (3, 'Priya', 'Bangalore')
AS target_customers(id, name, city);

CREATE OR REPLACE TEMP VIEW source_customers AS
SELECT * FROM VALUES
    (1, 'Anu', 'Bangalore'),
    (2, 'Ravi', 'Hyderabad'),
    (4, 'Kiran', 'Mumbai')
AS source_customers(id, name, city);

--Step 2: Identify inserts, updates, and deletes

SELECT
    COALESCE(s.id, t.id) AS id,
    COALESCE(s.name, t.name) AS name,
    COALESCE(s.city, t.city) AS city,

    CASE
        WHEN t.id IS NULL THEN 'INSERT'
        WHEN s.id IS NULL THEN 'DELETE'
        WHEN NOT (s.name <=> t.name)
          OR NOT (s.city <=> t.city) THEN 'UPDATE'
        ELSE 'NO CHANGE'
    END AS change_type

FROM target_customers t
FULL OUTER JOIN source_customers s
    ON t.id = s.id

ORDER BY id;

