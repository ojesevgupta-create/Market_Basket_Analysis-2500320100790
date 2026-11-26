-- Q1: Top 10 pairs by frequency
SELECT * FROM v_pair_rules
ORDER BY pair_count DESC, item_a, item_b
FETCH FIRST 10 ROWS ONLY;

-- Q2: Top 10 pairs by lift
SELECT * FROM v_pair_rules
ORDER BY lift DESC
FETCH FIRST 10 ROWS ONLY;

-- Q3: Top 10 items
SELECT i.item_name, c.basket_count,
       RANK() OVER (ORDER BY c.basket_count DESC) AS item_rank
FROM v_item_count c JOIN dim_item i ON i.item_id = c.item_id
ORDER BY item_rank
FETCH FIRST 10 ROWS ONLY;

-- Q4: Basket size distribution (includes single-item baskets)
SELECT basket_size, COUNT(*) AS baskets
FROM (SELECT transaction_id, COUNT(*) AS basket_size
      FROM fact_basket_item GROUP BY transaction_id)
GROUP BY basket_size
ORDER BY basket_size;
