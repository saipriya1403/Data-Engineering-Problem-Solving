CREATE OR REPLACE TEMP VIEW orders AS
SELECT * FROM VALUES
    (1001),
    (1002),
    (1004),
    (1005)
AS orders(order_id);

WITH order_sequence AS (
    SELECT
        order_id,
        LEAD(order_id) OVER (
            ORDER BY order_id
        ) AS next_order_id
    FROM orders
)

SELECT
    EXPLODE(
        SEQUENCE(order_id + 1, next_order_id - 1)
    ) AS missing_order_id
FROM order_sequence
WHERE next_order_id > order_id + 1;
