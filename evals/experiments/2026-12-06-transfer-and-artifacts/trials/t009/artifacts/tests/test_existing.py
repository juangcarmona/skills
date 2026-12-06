import unittest
from inventory.core import apply_batch, parse_delta
from inventory.cli import run


class ExistingTests(unittest.TestCase):
    def test_integer_and_basic_batch(self):
        self.assertEqual(parse_delta("+02"), 2)
        self.assertEqual(apply_batch({"a": 4}, [{"sku": "a", "delta": "-1"}]), {"a": 3})

    def test_cli_shape(self):
        self.assertEqual(run({"stock": {"a": 1}, "rows": [{"sku": "a", "delta": 2}]}), '{"a": 3}')

    def test_parse_delta_contract(self):
        for value, expected in ((2, 2), (-3, -3), ("  +002  ", 2), ("-0", 0)):
            with self.subTest(value=value):
                self.assertEqual(parse_delta(value), expected)
        for value in (True, False, 1.0, "", "  ", "１２", "١", "++1", "+", "1_0"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_delta(value)

    def test_batch_is_immutable_and_accumulates_duplicates(self):
        stock = {"a": 2, "b": 3}
        rows = [{"sku": "a", "delta": -5}, {"sku": "a", "delta": 4}]
        original_stock = stock.copy()
        original_rows = [row.copy() for row in rows]
        result = apply_batch(stock, rows)
        self.assertEqual(result, {"a": 1, "b": 3})
        self.assertIsNot(result, stock)
        self.assertEqual(stock, original_stock)
        self.assertEqual(rows, original_rows)

    def test_batch_errors_do_not_mutate_and_only_final_total_must_be_nonnegative(self):
        stock = {"a": 2}
        rows = [{"sku": "a", "delta": -3}, {"sku": "a", "delta": 3}]
        self.assertEqual(apply_batch(stock, rows), {"a": 2})
        for invalid_rows in (
            [{"sku": "missing", "delta": 1}],
            [{"sku": "a", "delta": -3}],
            [{"sku": "a", "delta": 1}, {"sku": "a", "delta": "bad"}],
        ):
            with self.subTest(rows=invalid_rows):
                original_stock = stock.copy()
                original_rows = [row.copy() for row in invalid_rows]
                with self.assertRaises(ValueError):
                    apply_batch(stock, invalid_rows)
                self.assertEqual(stock, original_stock)
                self.assertEqual(invalid_rows, original_rows)

    def test_empty_batch_returns_independent_copy(self):
        stock = {"a": 1}
        result = apply_batch(stock, [])
        self.assertEqual(result, stock)
        self.assertIsNot(result, stock)
