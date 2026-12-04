"""Order transformations. Pure functions, easy to unit test."""
from __future__ import annotations

import csv
from pathlib import Path


def read_orders(path: str | Path) -> list[dict]:
    """Read a CSV file into a list of dicts."""
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def add_total(rows: list[dict]) -> list[dict]:
    """Return new rows with total = qty * unit_price. Input is not modified."""
    out = []
    for row in rows:
        new = dict(row)
        new["total"] = round(int(row["qty"]) * float(row["unit_price"]), 2)
        out.append(new)
    return out


def summarize(rows: list[dict]) -> dict:
    """Return order count and revenue for rows that already have a total."""
    return {
        "orders": len(rows),
        "revenue": round(sum(float(r["total"]) for r in rows), 2),
    }


def apply_discount(rows: list[dict], pct: float) -> list[dict]:
    """Return new rows with total reduced by pct percent."""
    factor = 1 - pct / 100
    return [{**r, "total": round(r["total"] * factor, 2)} for r in rows]
