import unittest
from unittest.mock import Mock


def read_then_close(reader):
    try:
        value = reader.read()
    except BaseException:
        try:
            reader.close()
        except BaseException:
            pass
        raise
    reader.close()
    return value


class ReadThenCloseTests(unittest.TestCase):
    def test_returns_values_unchanged_and_closes_after_read(self):
        for value in (None, "", object()):
            with self.subTest(value=value):
                reader = Mock()
                reader.read.return_value = value
                self.assertIs(read_then_close(reader), value)
                self.assertEqual(reader.method_calls, [unittest.mock.call.read(), unittest.mock.call.close()])

    def test_read_failure_is_preserved_when_close_succeeds_or_fails(self):
        for close_error in (None, KeyboardInterrupt("close")):
            with self.subTest(close_error=close_error):
                read_error = SystemExit("read")
                reader = Mock()
                reader.read.side_effect = read_error
                reader.close.side_effect = close_error
                with self.assertRaises(SystemExit) as caught:
                    read_then_close(reader)
                self.assertIs(caught.exception, read_error)
                self.assertEqual(reader.method_calls, [unittest.mock.call.read(), unittest.mock.call.close()])

    def test_close_failure_after_success_is_propagated(self):
        close_error = KeyboardInterrupt("close")
        reader = Mock()
        reader.close.side_effect = close_error
        with self.assertRaises(KeyboardInterrupt) as caught:
            read_then_close(reader)
        self.assertIs(caught.exception, close_error)
        self.assertEqual(reader.method_calls, [unittest.mock.call.read(), unittest.mock.call.close()])


if __name__ == "__main__":
    unittest.main()
