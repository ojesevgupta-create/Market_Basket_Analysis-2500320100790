"""Market Basket Analysis: clean data, compute support/confidence/lift, export CSVs.
Run from anywhere:  python python/market_basket.py
"""
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "groceries.csv"
OUT = ROOT / "data" / "processed"
MIN_PAIR_COUNT = 50  # rare-pair filter (about 0.5% of baskets)


def load_raw(path):
    """One line = one basket. Returns a long table (transaction_id, item)."""
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for tid, line in enumerate(csv.reader(f), start=1):
            rows.extend((tid, item) for item in line)
    return pd.DataFrame(rows, columns=["transaction_id", "item"])


def clean(df):
    """Trim and lower-case names, drop blanks and repeated items in a basket."""
    df = df.copy()
    df["item"] = df["item"].str.strip().str.lower()
    blank = df["item"].isna() | (df["item"] == "")
    df = df[~blank]
    dup = df.duplicated(["transaction_id", "item"])
    stats = {"blank_items_removed": int(blank.sum()),
             "duplicate_lines_removed": int(dup.sum())}
    return df[~dup].reset_index(drop=True), stats


def pair_rules(df, min_count=MIN_PAIR_COUNT):
    """All item pairs bought together at least min_count times.
    support = both / N;  confidence(A->B) = both / A;  lift = confidence / (B / N)
    """
    baskets = df.groupby("transaction_id")["item"].apply(sorted)
    n = len(baskets)
    item_count = Counter(df["item"])
    pair_count = Counter(p for b in baskets for p in combinations(b, 2))
    rows = []
    for (a, b), c in pair_count.items():
        if c < min_count:
            continue
        rows.append({
            "item_a": a, "item_b": b, "pair_count": c,
            "support": c / n,
            "confidence_a_to_b": c / item_count[a],
            "confidence_b_to_a": c / item_count[b],
            "lift": c * n / (item_count[a] * item_count[b]),
        })
    cols = ["item_a", "item_b", "pair_count", "support",
            "confidence_a_to_b", "confidence_b_to_a", "lift"]
    return (pd.DataFrame(rows, columns=cols)
            .sort_values(["pair_count", "item_a", "item_b"], ascending=[False, True, True])
            .reset_index(drop=True))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    raw = load_raw(RAW)
    df, stats = clean(raw)
    sizes = df.groupby("transaction_id").size()
    n = len(sizes)
    rules = pair_rules(df)

    items = df["item"].value_counts().rename_axis("item").reset_index(name="basket_count")
    items["support"] = items["basket_count"] / n

    df.to_csv(OUT / "transaction_items.csv", index=False)
    items.to_csv(OUT / "item_summary.csv", index=False)
    rules.round(6).to_csv(OUT / "pair_rules.csv", index=False)
    sizes.rename("basket_size").reset_index().to_csv(OUT / "basket_sizes.csv", index=False)

    quality = {
        "raw_baskets": raw["transaction_id"].nunique(), "raw_item_lines": len(raw),
        **stats,
        "clean_baskets": n, "clean_item_lines": len(df),
        "distinct_items": df["item"].nunique(),
        "single_item_baskets": int((sizes == 1).sum()),
        "largest_basket": int(sizes.max()),
        "average_basket_size": round(float(sizes.mean()), 2),
        f"items_in_fewer_than_{MIN_PAIR_COUNT}_baskets": int((items["basket_count"] < MIN_PAIR_COUNT).sum()),
        f"pairs_with_count_at_least_{MIN_PAIR_COUNT}": len(rules),
    }
    report = ["# Data quality report", "", "| Check | Value |", "|---|---|"]
    report += [f"| {k.replace('_', ' ')} | {v} |" for k, v in quality.items()]
    (ROOT / "docs" / "data_quality_report.md").write_text("\n".join(report) + "\n")

    print(quality)
    print("\nTop 10 pairs by frequency\n", rules.head(10).to_string(index=False))
    print("\nTop 10 pairs by lift\n", rules.nlargest(10, "lift").to_string(index=False))


if __name__ == "__main__":
    main()
