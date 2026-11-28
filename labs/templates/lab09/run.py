"""run.py · run one of your query files and show the answer as a table.

    python run.py q1.sql

Builds a fresh database from food.sql every time, so nothing you run can damage the data.
"""
import sqlite3
import sys

if len(sys.argv) != 2:
    sys.exit("Usage: python run.py q1.sql")

db = sqlite3.connect(":memory:")
db.executescript(open("food.sql", encoding="utf-8").read())

sql = open(sys.argv[1], encoding="utf-8").read()
query = "\n".join(line for line in sql.splitlines() if not line.strip().startswith("--")).strip()
if not query:
    sys.exit(f"{sys.argv[1]} has no query yet. Write your SELECT under the comment.")

try:
    cursor = db.execute(query)
except sqlite3.Error as error:
    sys.exit(f"SQL error: {error}")

rows = cursor.fetchall()
names = [d[0] for d in cursor.description]
widths = [max(len(str(v)) for v in [n] + [r[i] for r in rows]) for i, n in enumerate(names)]
print("  ".join(n.ljust(w) for n, w in zip(names, widths)))
print("  ".join("-" * w for w in widths))
for r in rows:
    print("  ".join(str(v).ljust(w) for v, w in zip(r, widths)))
print(f"({len(rows)} row{'s' if len(rows) != 1 else ''})")
