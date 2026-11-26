-- Run AFTER importing the CSV into stg_items
INSERT INTO dim_item (item_name)
SELECT DISTINCT LOWER(TRIM(item)) FROM stg_items WHERE TRIM(item) IS NOT NULL;

INSERT INTO dim_transaction (transaction_id)
SELECT DISTINCT transaction_id FROM stg_items;

INSERT INTO fact_basket_item (transaction_id, item_id)
SELECT DISTINCT s.transaction_id, i.item_id
FROM stg_items s
JOIN dim_item i ON i.item_name = LOWER(TRIM(s.item));

COMMIT;

-- Reconciliation: expected 9835 baskets, 43367 lines, 169 items
SELECT COUNT(DISTINCT transaction_id) AS baskets,
       COUNT(*)                       AS basket_lines,
       COUNT(DISTINCT item_id)        AS items
FROM fact_basket_item;
