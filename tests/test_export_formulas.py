from orders.export import orders_to_csv


def test_formulas_are_escaped_but_numbers_are_not():
    text = orders_to_csv([{"id": 1, "customer": "=SUM(A1)", "status": "refunded", "total": "-5.00"}])
    assert text.splitlines()[1] == "1,'=SUM(A1),refunded,-5.00"
