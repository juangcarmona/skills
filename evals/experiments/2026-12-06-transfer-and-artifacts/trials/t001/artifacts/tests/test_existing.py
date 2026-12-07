import unittest
from inventory.core import apply_batch, parse_delta
from inventory.cli import run


class ExistingTests(unittest.TestCase):
    def test_integer_and_basic_batch(self):
        self.assertEqual(parse_delta("+02"), 2)
        self.assertEqual(apply_batch({"a": 4}, [{"sku": "a", "delta": "-1"}]), {"a": 3})

    def test_cli_shape(self):
        self.assertEqual(run({"stock": {"a": 1}, "rows": [{"sku": "a", "delta": 2}]}), '{"a": 3}')

    def test_parse_delta_accepts_only_supported_inputs(self):
        self.assertEqual(parse_delta(4), 4)
        self.assertEqual(parse_delta("  -002  "), -2)
        for value in (True, False, 1.0, "", "  ", "١", "²", "+", "--1", "1.0"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_delta(value)

    def test_batch_is_transactional_and_accumulates_duplicates(self):
        stock = {"a": 2, "b": 0}
        rows = [{"sku": "a", "delta": -5}, {"sku": "a", "delta": 4}]
        result = apply_batch(stock, rows)
        self.assertEqual(result, {"a": 1, "b": 0})
        self.assertIsNot(result, stock)
        self.assertEqual(stock, {"a": 2, "b": 0})
        self.assertEqual(rows, [{"sku": "a", "delta": -5}, {"sku": "a", "delta": 4}])

    def test_empty_batch_returns_independent_copy(self):
        stock = {"a": 2}
        result = apply_batch(stock, [])
        self.assertEqual(result, stock)
        self.assertIsNot(result, stock)

    def test_invalid_batch_leaves_stock_unchanged(self):
        stock = {"a": 1}
        rows = [{"sku": "a", "delta": 2}, {"sku": "a", "delta": "bad"}]
        with self.assertRaises(ValueError):
            apply_batch(stock, rows)
        self.assertEqual(stock, {"a": 1})
        self.assertEqual(rows, [{"sku": "a", "delta": 2}, {"sku": "a", "delta": "bad"}])

    def test_unknown_sku_and_negative_final_total_raise(self):
        with self.assertRaises(ValueError):
            apply_batch({"a": 1}, [{"sku": "missing", "delta": 1}])
        with self.assertRaises(ValueError):
            apply_batch({"a": 1}, [{"sku": "a", "delta": -2}])
