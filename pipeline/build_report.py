"""Build a small static HTML report into site/index.html."""
from __future__ import annotations

import html
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.transform import add_total, read_orders, summarize  # noqa: E402


def build(csv_path: str = "data/orders.csv", out_dir: str = "site") -> Path:
    rows = add_total(read_orders(csv_path))
    stats = summarize(rows)
    body = "".join(
        "<tr><td>{}</td><td>{}</td><td>{}</td><td>{:.2f}</td></tr>".format(
            html.escape(r["order_id"]),
            html.escape(r["customer"]),
            html.escape(r["qty"]),
            r["total"],
        )
        for r in rows
    )
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    page = (
        "<!doctype html><html><head><meta charset='utf-8'><title>Orders report</title>"
        "<style>body{font-family:Arial,sans-serif;margin:2rem}"
        "table{border-collapse:collapse}td,th{border:1px solid #999;padding:4px 10px}"
        "th{background:#800000;color:#fff}</style></head><body>"
        "<h1>Orders report</h1>"
        f"<p>Orders: <b>{stats['orders']}</b> | Revenue: <b>{stats['revenue']:.2f}</b></p>"
        f"<p>Built by GitHub Actions at {stamp}</p>"
        "<table><tr><th>Order</th><th>Customer</th><th>Qty</th><th>Total</th></tr>"
        f"{body}</table></body></html>"
    )
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    target = out / "index.html"
    target.write_text(page, encoding="utf-8")
    return target


if __name__ == "__main__":
    print("wrote", build())
