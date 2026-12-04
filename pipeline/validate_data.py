"""Data quality gate. Exits with code 1 if any rule fails.

Usage: python pipeline/validate_data.py [path-to-csv]
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

REQUIRED = ["order_id", "customer", "qty", "unit_price"]


def validate(rows: list[dict], header: list[str]) -> list[str]:
    """Return a list of human-readable problems (empty list means clean)."""
    problems: list[str] = []

    missing = [c for c in REQUIRED if c not in header]
    if missing:
        return [f"schema: missing columns {missing}"]

    seen: set[str] = set()
    for line, row in enumerate(rows, start=2):  # line 1 is the header
        order_id = (row["order_id"] or "").strip()
        if not order_id:
            problems.append(f"line {line}: order_id is empty")
        elif order_id in seen:
            problems.append(f"line {line}: duplicate order_id {order_id}")
        seen.add(order_id)

        try:
            if int(row["qty"]) <= 0:
                problems.append(f"line {line}: qty must be > 0")
        except (TypeError, ValueError):
            problems.append(f"line {line}: qty is not an integer")

        try:
            if float(row["unit_price"]) < 0:
                problems.append(f"line {line}: unit_price must be >= 0")
        except (TypeError, ValueError):
            problems.append(f"line {line}: unit_price is not a number")
    return problems


def main(argv: list[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else Path("data/orders.csv")
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        header = reader.fieldnames or []
        rows = list(reader)
    problems = validate(rows, header)
    if problems:
        print(f"FAILED: {len(problems)} problem(s) in {path}")
        for p in problems:
            print(" -", p)
        return 1
    print(f"OK: {len(rows)} rows in {path} passed all checks")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
