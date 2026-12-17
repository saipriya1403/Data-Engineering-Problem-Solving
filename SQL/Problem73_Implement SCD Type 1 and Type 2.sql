CREATE OR REPLACE TEMP VIEW dim_customer AS
SELECT * FROM VALUES
    (1, 'Anu', 'Chennai'),
    (2, 'Ravi', 'Hyderabad')
AS dim_customer(customer_id, name, city);

CREATE OR REPLACE TEMP VIEW source_customer AS
SELECT * FROM VALUES
    (1, 'Anu', 'Bangalore'),
    (2, 'Ravi', 'Hyderabad'),
    (3, 'Priya', 'Chennai')
AS source_customer(customer_id, name, city);

SELECT
    COALESCE(s.customer_id, t.customer_id) AS customer_id,
    COALESCE(s.name, t.name) AS name,
    COALESCE(s.city, t.city) AS city
FROM dim_customer t
FULL OUTER JOIN source_customer s
    ON t.customer_id = s.customer_id
ORDER BY customer_id;

--SCD Type 2 – Preserve historical versions
WITH changed_customers AS (
    SELECT
        t.customer_id,
        t.name,
        t.city,
        s.name AS new_name,
        s.city AS new_city
    FROM dim_customer t
    INNER JOIN source_customer s
        ON t.customer_id = s.customer_id
    WHERE NOT (t.name <=> s.name)
       OR NOT (t.city <=> s.city)
),

unchanged_customers AS (
    SELECT
        t.customer_id,
        t.name,
        t.city,
        DATE '2026-01-01' AS effective_from,
        DATE '9999-12-31' AS effective_to,
        TRUE AS is_current
    FROM dim_customer t
    LEFT ANTI JOIN changed_customers c
        ON t.customer_id = c.customer_id
),

old_versions AS (
    SELECT
        customer_id,
        name,
        city,
        DATE '2026-01-01' AS effective_from,
        DATE '2026-12-17' AS effective_to,
        FALSE AS is_current
    FROM changed_customers
),

new_versions AS (
    SELECT
        s.customer_id,
        s.name,
        s.city,
        DATE '2026-12-17' AS effective_from,
        DATE '9999-12-31' AS effective_to,
        TRUE AS is_current
    FROM source_customer s
    LEFT ANTI JOIN dim_customer t
        ON s.customer_id = t.customer_id
    UNION ALL
    SELECT
        customer_id,
        new_name,
        new_city,
        DATE '2026-12-17',
        DATE '9999-12-31',
        TRUE
    FROM changed_customers
)

SELECT * FROM unchanged_customers
UNION ALL
SELECT * FROM old_versions
UNION ALL
SELECT * FROM new_versions
ORDER BY customer_id, effective_from;


