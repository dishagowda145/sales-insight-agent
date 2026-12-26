"""Scores the agent against answers computed directly from the database."""
import sqlite3, time
from agent import ask

db = sqlite3.connect("sales.db")
def one(sql): return str(db.execute(sql).fetchone()[0])

cases = []
for r in ["North", "South", "East", "West"]:
    cases.append((f"Total units sold in {r} in 2026? Reply with digits, no commas.",
                  one(f"SELECT SUM(units) FROM sales WHERE region='{r}'")))
    cases.append((f"Which product sold the most units in {r}?",
                  one(f"SELECT product FROM sales WHERE region='{r}' GROUP BY product ORDER BY SUM(units) DESC")))
cases.append(("Which region had a big sales drop in November?", "South"))

passed, start = 0, time.time()
for i, (q, expected) in enumerate(cases):
    answer = ask(q, f"eval-{i}")
    ok = expected.lower() in answer.replace(",", "").lower()
    passed += ok
    print("PASS" if ok else "FAIL", q, "| expected", expected)
print(f"Accuracy {passed}/{len(cases)}, avg {(time.time()-start)/len(cases):.1f}s")
