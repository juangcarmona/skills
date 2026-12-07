def parse_delta(value):
    return int(value)


def apply_batch(stock, rows):
    for row in rows:
        stock[row["sku"]] += parse_delta(row["delta"])
    return stock
