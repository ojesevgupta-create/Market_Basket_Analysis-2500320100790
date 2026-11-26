"""Edge-case tests.  Run:  python python/test_market_basket.py"""
import pandas as pd
from market_basket import clean, pair_rules


def frame(baskets):
    return pd.DataFrame([(t, i) for t, b in enumerate(baskets, 1) for i in b],
                        columns=["transaction_id", "item"])


def test_duplicate_lines():
    df, s = clean(frame([["Milk ", "milk", "bread", ""]]))
    assert len(df) == 2 and s["duplicate_lines_removed"] == 1 and s["blank_items_removed"] == 1


def test_single_item_baskets_make_no_pairs_but_count_in_support():
    r = pair_rules(frame([["a", "b"], ["a"], ["b"], ["c"]]), min_count=1)
    assert len(r) == 1 and r.loc[0, "support"] == 0.25


def test_rare_items_filtered():
    r = pair_rules(frame([["a", "b"], ["a", "b"], ["a", "z"]]), min_count=2)
    assert list(r["item_b"]) == ["b"]


def test_metrics_by_hand():
    # N=4, a in 3, b in 2, both in 2
    r = pair_rules(frame([["a", "b"], ["a", "b"], ["a"], ["c"]]), min_count=1).iloc[0]
    assert r["support"] == 0.5
    assert abs(r["confidence_a_to_b"] - 2 / 3) < 1e-9
    assert r["confidence_b_to_a"] == 1
    assert abs(r["lift"] - 4 / 3) < 1e-9


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
