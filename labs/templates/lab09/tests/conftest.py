"""Shared helpers: build the database from food.sql, run a student's query file, compare the rows."""
import sqlite3
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def answer(filename):
    path = ROOT / filename
    if not path.exists():
        pytest.fail(f"{filename} is missing")
    sql = path.read_text(encoding="utf-8")
    query = "\n".join(l for l in sql.splitlines() if not l.strip().startswith("--")).strip()
    if not query:
        pytest.fail(f"{filename} has no query yet")
    if not query.lstrip("( \n").upper().startswith("SELECT"):
        pytest.fail(f"{filename} must be one SELECT query")
    db = sqlite3.connect(":memory:")
    db.executescript((ROOT / "food.sql").read_text(encoding="utf-8"))
    try:
        return db.execute(query.rstrip(";")).fetchall()
    except sqlite3.Error as error:
        pytest.fail(f"{filename}: SQL error: {error}")


def check(filename, expected):
    rows = answer(filename)
    if rows == expected:
        return
    if rows and len(rows[0]) != len(expected[0]):
        pytest.fail(f"{filename}: expected {len(expected[0])} column(s), got {len(rows[0])}. Read 'Columns, in this order' in the file.")
    if sorted(map(repr, rows)) == sorted(map(repr, expected)):
        pytest.fail(f"{filename}: the rows are right but the order is wrong. Check ORDER BY.")
    if len(rows) != len(expected):
        pytest.fail(f"{filename}: expected {len(expected)} row(s), got {len(rows)}. First row you returned: {rows[0] if rows else 'nothing'}")
    pytest.fail(f"{filename}: wrong values. First row expected {expected[0]}, got {rows[0]}")
