def parse_delta(value):
    if isinstance(value, bool):
        raise ValueError("delta must be an integer or signed ASCII decimal string")
    if isinstance(value, int):
        return value
    if not isinstance(value, str):
        raise ValueError("delta must be an integer or signed ASCII decimal string")

    text = value.strip()
    digits = text[1:] if text[:1] in ("+", "-") else text
    if not digits or any(char < "0" or char > "9" for char in digits):
        raise ValueError("delta must be an integer or signed ASCII decimal string")
    return int(text)


def apply_batch(stock, rows):
    updated = dict(stock)
    totals = {}
    for row in rows:
        sku = row["sku"]
        if sku not in stock:
            raise ValueError("unknown SKU: " + str(sku))
        totals[sku] = totals.get(sku, 0) + parse_delta(row["delta"])

    for sku, delta in totals.items():
        final_total = stock[sku] + delta
        if final_total < 0:
            raise ValueError("final stock cannot be negative for SKU: " + str(sku))
        updated[sku] = final_total
    return updated
