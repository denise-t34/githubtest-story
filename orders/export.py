import csv
import io

COLUMNS = ["id", "customer", "status", "total"]


def orders_to_csv(orders):
    """Return the given orders as CSV text."""
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=COLUMNS, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(orders)
    return out.getvalue()
