def page(rows, number, size):
    start = (number - 1) * size
    return rows[start:start + size + 1]
