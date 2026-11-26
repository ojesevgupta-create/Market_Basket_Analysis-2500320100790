"""Run the self-join logic in SQLite and compare every pair count with Python.
This checks the logic only; run sql/ in Oracle as well."""
import sqlite3
from pathlib import Path
import pandas as pd

P = Path(__file__).resolve().parents[1] / "data" / "processed"
con = sqlite3.connect(":memory:")
pd.read_csv(P / "transaction_items.csv").to_sql("f", con, index=False)
con.execute("CREATE INDEX ix ON f(transaction_id, item)")
sql = pd.read_sql("""
 SELECT a.item AS item_a, b.item AS item_b, COUNT(*) AS pair_count
 FROM f a JOIN f b ON a.transaction_id=b.transaction_id AND a.item<b.item
 GROUP BY a.item, b.item HAVING COUNT(*)>=50""", con)
py = pd.read_csv(P / "pair_rules.csv")
m = py.merge(sql, on=["item_a", "item_b"], how="outer", suffixes=("_py", "_sql"))
bad = m[m.pair_count_py != m.pair_count_sql]
print(f"Python pairs: {len(py)}, SQL pairs: {len(sql)}, mismatches: {len(bad)}")
assert bad.empty
