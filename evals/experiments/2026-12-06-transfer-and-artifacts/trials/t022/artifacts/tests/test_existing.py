import unittest
from inventory.core import apply_batch, parse_delta
from inventory.cli import run


class ExistingTests(unittest.TestCase):
    def test_integer_and_basic_batch(self):
        self.assertEqual(parse_delta("+02"), 2)
        self.assertEqual(apply_batch({"a": 4}, [{"sku": "a", "delta": "-1"}]), {"a": 3})

    def test_cli_shape(self):
        self.assertEqual(run({"stock": {"a": 1}, "rows": [{"sku": "a", "delta": 2}]}), '{"a": 3}')

    def test_parse_delta_accepts_integers_and_ascii_strings(self):
        for value, expected in [(0, 0), (-3, -3), ("  +002  ", 2), ("-00", 0), ("123", 123)]:
            with self.subTest(value=value):
                self.assertEqual(parse_delta(value), expected)

    def test_parse_delta_rejects_other_values(self):
        for value in [True, False, 1.0, None, "", "  ", "+", "--1", "1.0", "١", "１", "1_0"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_delta(value)

    def test_batch_accumulates_duplicates_before_checking_final_stock(self):
        stock = {"a": 1, "b": 4}
        rows = [{"sku": "a", "delta": -3}, {"sku": "a", "delta": "+02"}]
        self.assertEqual(apply_batch(stock, rows), {"a": 0, "b": 4})
        self.assertEqual(stock, {"a": 1, "b": 4})
        self.assertEqual(rows, [{"sku": "a", "delta": -3}, {"sku": "a", "delta": "+02"}])

    def test_empty_batch_returns_independent_copy(self):
        stock = {"a": 1}
        result = apply_batch(stock, [])
        self.assertEqual(result, stock)
        self.assertIsNot(result, stock)
        result["a"] = 2
        self.assertEqual(stock, {"a": 1})

    def test_batch_errors_do_not_mutate_inputs(self):
        for rows in [
            [{"sku": "a", "delta": 1}, {"sku": "missing", "delta": 1}],
            [{"sku": "a", "delta": 1}, {"sku": "a", "delta": True}],
            [{"sku": "a", "delta": 1}, {"sku": "a", "delta": -3}],
        ]:
            with self.subTest(rows=rows):
                stock = {"a": 1}
                original_rows = [row.copy() for row in rows]
                with self.assertRaises(ValueError):
                    apply_batch(stock, rows)
                self.assertEqual(stock, {"a": 1})
                self.assertEqual(rows, original_rows)
