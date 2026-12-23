import csv
import io

COLUMNS = ["id", "customer", "status", "total"]


def _safe(value):
    """Prefix text that a spreadsheet would run as a formula."""
    text = str(value)
    if not text.startswith(("=", "+", "-", "@")):
        return text
    try:
        float(text)
        return text
    except ValueError:
        return "'" + text


def orders_to_csv(orders):
    """Return the given orders as CSV text."""
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=COLUMNS)
    writer.writeheader()
    for order in orders:
        writer.writerow({c: _safe(order.get(c, "")) for c in COLUMNS})
    return out.getvalue()
