import csv
import io


def read_rows(text):
    """Return CSV rows as dicts. Empty extra cells from trailing commas are ignored."""
    reader = csv.reader(io.StringIO(text))
    header = next(reader)
    rows = []
    for cells in reader:
        if not cells:
            continue
        if any(cells[len(header):]):
            raise ValueError(f"line {reader.line_num}: too many values")
        rows.append(dict(zip(header, cells)))
    return rows
