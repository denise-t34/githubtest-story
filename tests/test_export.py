import csv
import datetime
import io

from orders.export import orders_to_csv
from orders.export_name import export_filename


def test_escapes_special_characters():
    order = {"id": "1", "customer": 'Lee, "Sam"\nLtd', "status": "paid", "total": "12.50"}
    assert list(csv.DictReader(io.StringIO(orders_to_csv([order]), newline=""))) == [order]


def test_filename_has_date():
    assert export_filename(datetime.date(2026, 12, 18)) == "orders-2026-12-18.csv"
