from orders.csv_import import read_rows


def test_trailing_comma_keeps_the_row():
    assert read_rows("id,total\n1,10,\n2,20\n") == [{"id": "1", "total": "10"}, {"id": "2", "total": "20"}]


def test_real_extra_value_is_reported():
    try:
        read_rows("id,total\n1,10,99\n")
    except ValueError as error:
        assert "line 2" in str(error)
    else:
        raise AssertionError("expected an error")
