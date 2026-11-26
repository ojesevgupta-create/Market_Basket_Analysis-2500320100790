# Insights summary

## Top 10 pairs by frequency
| # | Item A | Item B | Count | Support | Conf A→B | Conf B→A | Lift |
|---|---|---|---|---|---|---|---|
| 1 | other vegetables | whole milk | 736 | 7.48% | 38.7% | 29.3% | 1.51 |
| 2 | rolls/buns | whole milk | 557 | 5.66% | 30.8% | 22.2% | 1.21 |
| 3 | whole milk | yogurt | 551 | 5.60% | 21.9% | 40.2% | 1.57 |
| 4 | root vegetables | whole milk | 481 | 4.89% | 44.9% | 19.1% | 1.76 |
| 5 | other vegetables | root vegetables | 466 | 4.74% | 24.5% | 43.5% | 2.25 |
| 6 | other vegetables | yogurt | 427 | 4.34% | 22.4% | 31.1% | 1.61 |
| 7 | other vegetables | rolls/buns | 419 | 4.26% | 22.0% | 23.2% | 1.20 |
| 8 | tropical fruit | whole milk | 416 | 4.23% | 40.3% | 16.6% | 1.58 |
| 9 | soda | whole milk | 394 | 4.01% | 23.0% | 15.7% | 0.90 |
| 10 | rolls/buns | soda | 377 | 3.83% | 20.8% | 22.0% | 1.20 |

## Top 10 pairs by lift (pairs in at least 50 baskets)
| # | Item A | Item B | Count | Support | Conf A→B | Conf B→A | Lift |
|---|---|---|---|---|---|---|---|
| 1 | ham | white bread | 50 | 0.51% | 19.5% | 12.1% | 4.64 |
| 2 | herbs | root vegetables | 69 | 0.70% | 43.1% | 6.4% | 3.96 |
| 3 | berries | whipped/sour cream | 89 | 0.90% | 27.2% | 12.6% | 3.80 |
| 4 | hygiene articles | napkins | 60 | 0.61% | 18.5% | 11.7% | 3.54 |
| 5 | chicken | frozen vegetables | 66 | 0.67% | 15.6% | 14.0% | 3.25 |
| 6 | sausage | sliced cheese | 69 | 0.70% | 7.5% | 28.6% | 3.05 |
| 7 | beef | root vegetables | 171 | 1.74% | 33.1% | 16.0% | 3.04 |
| 8 | chocolate | waffles | 57 | 0.58% | 11.7% | 15.1% | 3.04 |
| 9 | chocolate | long life bakery product | 52 | 0.53% | 10.7% | 14.1% | 2.85 |
| 10 | onions | root vegetables | 93 | 0.95% | 30.5% | 8.7% | 2.80 |

## Findings
1. whole milk is the most common item, in 25.6% of baskets, so it appears in many of the frequent pairs.
2. Other vegetables + whole milk is the most frequent pair (736 baskets, 7.5%).
3. Ham + white bread has the highest lift (4.64): bought together about 4.6 times as often as expected if independent. It rests on only 50 baskets.
4. Frequent is not the same as associated: soda + whole milk is in 394 baskets but has lift 0.90, below 1.
5. 2159 of 9835 baskets (22%) hold one item, so they form no pairs but still count in support.

## Suggested actions (ideas to test, not proven effects)
- Place high-lift items near each other (berries and whipped/sour cream; beef and root vegetables).
- Try bundle offers on high-lift pairs and compare sales before and after.

## Limitations
- No dates, prices, quantities or store information, so no trend or revenue analysis.
- Association does not show that one purchase causes the other.
