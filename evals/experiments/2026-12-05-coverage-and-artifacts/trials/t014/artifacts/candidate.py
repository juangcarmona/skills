from collections.abc import Iterable
from typing import Any


def window(
    events: Iterable[tuple[int, Any]],
    start: int,
    end: int,
) -> list[Any]:
    if start > end:
        raise ValueError("start must be less than or equal to end")

    return [
        payload
        for timestamp, payload in events
        if start <= timestamp < end
    ]
