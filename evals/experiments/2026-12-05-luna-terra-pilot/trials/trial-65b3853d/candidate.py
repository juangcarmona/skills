"""Read once, then close once while preserving the read result or exception."""


def read_then_close(reader):
    try:
        result = reader.read()
    except BaseException:
        try:
            reader.close()
        except BaseException:
            pass
        raise
    reader.close()
    return result


# Essential verification cases (included for callers; not executed here).
if __name__ == "__main__":
    import unittest
    from unittest.mock import Mock

    class ReadThenCloseTests(unittest.TestCase):
        def test_returns_values_unchanged_and_calls_each_once(self):
            for value in (None, "", b"data", 0):
                with self.subTest(value=value):
                    reader = Mock()
                    reader.read.return_value = value
                    self.assertIs(read_then_close(reader), value)
                    reader.read.assert_called_once_with()
                    reader.close.assert_called_once_with()

        def test_read_failure_wins_over_close_failure_by_identity(self):
            read_error = KeyboardInterrupt("read")
            reader = Mock()
            reader.read.side_effect = read_error
            reader.close.side_effect = RuntimeError("close")

            with self.assertRaises(BaseException) as caught:
                read_then_close(reader)

            self.assertIs(caught.exception, read_error)
            reader.read.assert_called_once_with()
            reader.close.assert_called_once_with()

        def test_close_failure_propagates_after_successful_read(self):
            close_error = RuntimeError("close")
            reader = Mock()
            reader.read.return_value = "value"
            reader.close.side_effect = close_error

            with self.assertRaises(RuntimeError) as caught:
                read_then_close(reader)

            self.assertIs(caught.exception, close_error)
            reader.read.assert_called_once_with()
            reader.close.assert_called_once_with()


    unittest.main()
