"""Save chart images from data/processed.  Run: python python/make_charts.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P, OUT = ROOT / "data" / "processed", ROOT / "images"
OUT.mkdir(exist_ok=True)
BLUE = "#2a78d6"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 11})


def save(name):
    plt.tight_layout()
    plt.savefig(OUT / name, dpi=200)
    plt.close()


def barh(labels, values, title, xlabel, fmt, name):
    plt.figure(figsize=(9, 5.5))
    bars = plt.barh(labels, values, color=BLUE, height=0.65)
    plt.bar_label(bars, fmt=fmt, padding=3, fontsize=9)
    plt.gca().invert_yaxis()
    plt.margins(x=0.1)
    plt.title(title)
    plt.xlabel(xlabel)
    save(name)


items = pd.read_csv(P / "item_summary.csv").head(10)
barh(items["item"], items["basket_count"], "Top 10 items", "Baskets", "%d", "1_top_items.png")

rules = pd.read_csv(P / "pair_rules.csv")
for data, col, title, xlabel, fmt, name in [
    (rules.head(10), "pair_count", "Top 10 item pairs by frequency", "Baskets with both items", "%d", "2_top_pairs.png"),
    (rules.nlargest(10, "lift"), "lift", "Top 10 item pairs by lift", "Lift", "%.2f", "3_top_lift.png"),
]:
    barh(data["item_a"] + " + " + data["item_b"], data[col], title, xlabel, fmt, name)

sizes = pd.read_csv(P / "basket_sizes.csv")["basket_size"].value_counts().sort_index()
plt.figure(figsize=(9, 5))
plt.bar(sizes.index, sizes.values, color=BLUE)
plt.title("Basket size distribution")
plt.xlabel("Items in basket")
plt.ylabel("Baskets")
save("4_basket_sizes.png")
