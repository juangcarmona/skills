import json
from .core import apply_batch


def run(payload):
    return json.dumps(apply_batch(payload["stock"], payload["rows"]), sort_keys=True)
