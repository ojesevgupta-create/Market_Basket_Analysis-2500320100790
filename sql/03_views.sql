CREATE OR REPLACE VIEW v_item_count AS
SELECT item_id, COUNT(*) AS basket_count
FROM fact_basket_item
GROUP BY item_id;

-- Self-join: a.item_id < b.item_id counts each pair once
CREATE OR REPLACE VIEW v_pair_count AS
SELECT a.item_id AS item_id_1, b.item_id AS item_id_2, COUNT(*) AS pair_count
FROM fact_basket_item a
JOIN fact_basket_item b
  ON a.transaction_id = b.transaction_id AND a.item_id < b.item_id
GROUP BY a.item_id, b.item_id
HAVING COUNT(*) >= 50;

-- item_a is the alphabetically first name, matching the Python output
CREATE OR REPLACE VIEW v_pair_rules AS
WITH n AS (SELECT COUNT(*) AS total FROM dim_transaction),
p AS (
  SELECT CASE WHEN x.item_name < y.item_name THEN x.item_name ELSE y.item_name END AS item_a,
         CASE WHEN x.item_name < y.item_name THEN y.item_name ELSE x.item_name END AS item_b,
         CASE WHEN x.item_name < y.item_name THEN cx.basket_count ELSE cy.basket_count END AS count_a,
         CASE WHEN x.item_name < y.item_name THEN cy.basket_count ELSE cx.basket_count END AS count_b,
         pc.pair_count
  FROM v_pair_count pc
  JOIN dim_item x      ON x.item_id = pc.item_id_1
  JOIN dim_item y      ON y.item_id = pc.item_id_2
  JOIN v_item_count cx ON cx.item_id = pc.item_id_1
  JOIN v_item_count cy ON cy.item_id = pc.item_id_2
)
SELECT p.item_a, p.item_b, p.pair_count,
       p.pair_count / n.total                         AS support,
       p.pair_count / p.count_a                       AS confidence_a_to_b,
       p.pair_count / p.count_b                       AS confidence_b_to_a,
       (p.pair_count * n.total) / (p.count_a * p.count_b) AS lift
FROM p CROSS JOIN n;
