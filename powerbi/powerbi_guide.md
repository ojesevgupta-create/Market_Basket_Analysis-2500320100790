# Power BI dashboard build guide

## Load
Get Data > Text/CSV: `transaction_items.csv`, `item_summary.csv`, `pair_rules.csv`, `basket_sizes.csv` (from `data/processed`).

## Model
- `item_summary[item]` 1 → * `transaction_items[item]`
- `basket_sizes[transaction_id]` 1 → * `transaction_items[transaction_id]`
- Leave `pair_rules` unrelated (it has two item columns).

## DAX measures
    Total Baskets = DISTINCTCOUNT(basket_sizes[transaction_id])
    Item Lines = COUNTROWS(transaction_items)
    Distinct Items = DISTINCTCOUNT(transaction_items[item])
    Avg Basket Size = AVERAGE(basket_sizes[basket_size])
    Single Item Basket % =
        DIVIDE(CALCULATE(COUNTROWS(basket_sizes), basket_sizes[basket_size] = 1),
               COUNTROWS(basket_sizes))
    Max Lift = MAX(pair_rules[lift])

## Pages
1. **Overview:** cards for the first five measures; bar chart of top 10 items; column chart of basket size.
2. **Pair matrix:** Matrix with `item_a` rows, `item_b` columns, `lift` values, colour-scale formatting. Filter to the top 15 items so it stays readable.
3. **Rules explorer:** table of all pair columns; slicers for `item_a`, `item_b`, `lift` (range) and `pair_count` (range); scatter of support vs confidence_a_to_b.
4. **Item drill-through:** add `item_a` as the drill-through field; show its partners by confidence_a_to_b and lift.
   Note: this covers pairs where the item is `item_a` only. For all partners, append a swapped copy of `pair_rules` in Power Query.

## Check
Total Baskets = 9835, Item Lines = 43367, Distinct Items = 169.
