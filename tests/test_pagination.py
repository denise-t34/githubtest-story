from orders.pagination import page, page_count


def test_full_last_page():
    rows = list(range(50))
    assert page_count(len(rows), 25) == 2
    assert page(rows, 2, 25) == list(range(25, 50))
