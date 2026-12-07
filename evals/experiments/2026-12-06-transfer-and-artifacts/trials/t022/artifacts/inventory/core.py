def parse_delta(value):
    if isinstance(value, bool):
        raise ValueError("Invalid delta")
    if isinstance(value, int):
        return value
    if not isinstance(value, str):
        raise ValueError("Invalid delta")

    text = value.strip()
    digits = text[1:] if text.startswith(("+", "-")) else text
    if not digits or any(char < "0" or char > "9" for char in digits):
        raise ValueError("Invalid delta")
    return int(text)


def apply_batch(stock, rows):
    result = stock.copy()
    for row in rows:
        sku = row["sku"]
        if sku not in stock:
            raise ValueError("Unknown SKU")
        result[sku] += parse_delta(row["delta"])
    if any(value < 0 for value in result.values()):
        raise ValueError("Negative final stock")
    return result
