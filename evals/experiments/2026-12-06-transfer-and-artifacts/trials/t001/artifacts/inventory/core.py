def parse_delta(value):
    if isinstance(value, bool):
        raise ValueError("delta must be an integer or signed ASCII decimal string")
    if isinstance(value, int):
        return value
    if not isinstance(value, str):
        raise ValueError("delta must be an integer or signed ASCII decimal string")

    text = value.strip()
    digits = text[1:] if text.startswith(("+", "-")) else text
    if not digits or any(char < "0" or char > "9" for char in digits):
        raise ValueError("delta must be an integer or signed ASCII decimal string")
    return int(text)


def apply_batch(stock, rows):
    result = stock.copy()
    totals = {}
    for row in rows:
        sku = row["sku"]
        if sku not in stock:
            raise ValueError(f"unknown SKU: {sku}")
        totals[sku] = totals.get(sku, stock[sku]) + parse_delta(row["delta"])

    if any(total < 0 for total in totals.values()):
        raise ValueError("final stock total must be nonnegative")
    result.update(totals)
    return result
