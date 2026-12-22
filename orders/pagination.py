def page_count(total, size):
    return (total + size - 1) // size


def page(rows, number, size):
    start = (number - 1) * size
    return rows[start:start + size]
