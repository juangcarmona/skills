import unittest
from inventory.core import apply_batch, parse_delta
from inventory.cli import run


class ExistingTests(unittest.TestCase):
    def test_integer_and_basic_batch(self):
        self.assertEqual(parse_delta("+02"), 2)
        self.assertEqual(apply_batch({"a": 4}, [{"sku": "a", "delta": "-1"}]), {"a": 3})

    def test_cli_shape(self):
        self.assertEqual(run({"stock": {"a": 1}, "rows": [{"sku": "a", "delta": 2}]}), '{"a": 3}')

    def test_parse_delta_valid_values(self):
        for value, expected in [(0, 0), (-3, -3), ("  -002  ", -2), ("+0", 0), ("001", 1)]:
            with self.subTest(value=value):
                self.assertEqual(parse_delta(value), expected)

    def test_parse_delta_rejects_invalid_values(self):
        for value in [True, False, 1.0, None, "", "  ", "+", "--1", "1.0", "1_0", "١", "１２"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_delta(value)

    def test_duplicate_rows_allow_negative_intermediate_total(self):
        stock = {"a": 1, "b": 3}
        rows = [{"sku": "a", "delta": -4}, {"sku": "a", "delta": "+03"}]
        result = apply_batch(stock, rows)
        self.assertEqual(result, {"a": 0, "b": 3})
        self.assertIsNot(result, stock)
        self.assertEqual(stock, {"a": 1, "b": 3})
        self.assertEqual(rows, [{"sku": "a", "delta": -4}, {"sku": "a", "delta": "+03"}])

    def test_errors_leave_inputs_unchanged(self):
        for rows in [
            [{"sku": "a", "delta": 1}, {"sku": "missing", "delta": 0}],
            [{"sku": "a", "delta": 1}, {"sku": "a", "delta": True}],
            [{"sku": "a", "delta": -3}],
        ]:
            with self.subTest(rows=rows):
                stock = {"a": 2}
                original_rows = [row.copy() for row in rows]
                with self.assertRaises(ValueError):
                    apply_batch(stock, rows)
                self.assertEqual(stock, {"a": 2})
                self.assertEqual(rows, original_rows)

    def test_empty_batch_returns_independent_copy(self):
        stock = {"a": 2}
        result = apply_batch(stock, [])
        self.assertEqual(result, stock)
        self.assertIsNot(result, stock)
        result["a"] = 0
        self.assertEqual(stock, {"a": 2})
