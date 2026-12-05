import unittest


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
    class Reader:
        def __init__(self, value=None, read_error=None, close_error=None):
            self.value = value
            self.read_error = read_error
            self.close_error = close_error
            self.calls = []

        def read(self):
            self.calls.append("read")
            if self.read_error is not None:
                raise self.read_error
            return self.value

        def close(self):
            self.calls.append("close")
            if self.close_error is not None:
                raise self.close_error

    def test_returns_values_unchanged(self):
        for value in (None, "", [], object()):
            with self.subTest(value=value):
                reader = self.Reader(value=value)
                self.assertIs(read_then_close(reader), value)
                self.assertEqual(reader.calls, ["read", "close"])

    def test_read_failure_takes_precedence_over_close_failure(self):
        for close_error in (None, KeyboardInterrupt("close")):
            with self.subTest(close_error=close_error):
                read_error = SystemExit("read")
                reader = self.Reader(read_error=read_error, close_error=close_error)
                with self.assertRaises(SystemExit) as caught:
                    read_then_close(reader)
                self.assertIs(caught.exception, read_error)
                self.assertEqual(reader.calls, ["read", "close"])

    def test_close_failure_after_success_propagates(self):
        close_error = KeyboardInterrupt("close")
        reader = self.Reader(value=None, close_error=close_error)
        with self.assertRaises(KeyboardInterrupt) as caught:
            read_then_close(reader)
        self.assertIs(caught.exception, close_error)
        self.assertEqual(reader.calls, ["read", "close"])


if __name__ == "__main__":
    unittest.main()
