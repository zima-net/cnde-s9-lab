from pathlib import Path

from pipeline.validate_data import main, validate

ROOT = Path(__file__).resolve().parent.parent
HEADER = ["order_id", "customer", "qty", "unit_price"]


def test_clean_rows_pass():
    rows = [{"order_id": "1", "customer": "A", "qty": "1", "unit_price": "2"}]
    assert validate(rows, HEADER) == []


def test_duplicate_id_detected():
    row = {"order_id": "1", "customer": "A", "qty": "1", "unit_price": "2"}
    assert any("duplicate" in p for p in validate([row, dict(row)], HEADER))


def test_missing_column_detected():
    assert validate([], ["order_id"])[0].startswith("schema")


def test_sample_data_is_valid():
    assert main(["x", str(ROOT / "data" / "orders.csv")]) == 0


def test_bad_data_is_rejected():
    assert main(["x", str(ROOT / "data" / "orders_bad.csv")]) == 1
