import unittest
from inventory.core import apply_batch, parse_delta
from inventory.cli import run


class ExistingTests(unittest.TestCase):
    def test_integer_and_basic_batch(self):
        self.assertEqual(parse_delta("+02"), 2)
        self.assertEqual(apply_batch({"a": 4}, [{"sku": "a", "delta": "-1"}]), {"a": 3})

    def test_cli_shape(self):
        self.assertEqual(run({"stock": {"a": 1}, "rows": [{"sku": "a", "delta": 2}]}), '{"a": 3}')
