CREATE OR REPLACE TEMP VIEW source_orders AS
SELECT * FROM VALUES
    (101, '2026-12-08', 500),
    (102, '2026-12-10', 700),
    (103, '2026-12-11', 900),
    (104, '2026-12-12', 650),
    (105, '2026-12-13', 800)
AS source_orders(order_id, order_date, amount);

CREATE OR REPLACE TEMP VIEW load_config AS
SELECT DATE '2026-12-10' AS last_loaded_date;

SELECT
    s.order_id,
    s.order_date,
    s.amount
FROM source_orders s
CROSS JOIN load_config c
WHERE s.order_date > c.last_loaded_date
ORDER BY s.order_date;

