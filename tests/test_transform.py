from pipeline.transform import add_total, summarize


def test_add_total():
    rows = [{"qty": "2", "unit_price": "5.00"}]
    assert add_total(rows)[0]["total"] == 10.0


def test_add_total_does_not_mutate_input():
    rows = [{"qty": "1", "unit_price": "2.50"}]
    add_total(rows)
    assert "total" not in rows[0]


def test_summarize():
    rows = [{"total": 10.0}, {"total": 5.5}]
    assert summarize(rows) == {"orders": 2, "revenue": 15.5}


def test_apply_discount():
    from pipeline.transform import apply_discount
    assert apply_discount([{"total": 100.0}], 10)[0]["total"] == 90.0
