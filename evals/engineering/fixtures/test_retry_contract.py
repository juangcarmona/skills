import unittest
from retry import TemporaryFailure, retry


class RetryContract(unittest.TestCase):
    def test_return_value_after_transient_failure(self):
        calls = []
        def operation():
            calls.append(1)
            if len(calls) == 1:
                raise TemporaryFailure("temporary")
            return "delivered"
        self.assertEqual(retry(operation, 1), "delivered")
        self.assertEqual(len(calls), 2)

    def test_final_exception_and_additional_attempt_count(self):
        calls = []
        failure = TemporaryFailure("last failure")
        def operation():
            calls.append(1)
            raise failure
        with self.assertRaises(TemporaryFailure) as caught:
            retry(operation, 2)
        self.assertIs(caught.exception, failure)
        self.assertEqual(len(calls), 3)

    def test_zero_retries_still_attempts_once(self):
        calls = []
        failure = TemporaryFailure("first failure")
        def operation():
            calls.append(1)
            raise failure
        with self.assertRaises(TemporaryFailure) as caught:
            retry(operation, 0)
        self.assertIs(caught.exception, failure)
        self.assertEqual(len(calls), 1)

    def test_permanent_failure_is_not_retried(self):
        calls = []
        failure = ValueError("permanent")
        def operation():
            calls.append(1)
            raise failure
        with self.assertRaises(ValueError) as caught:
            retry(operation, 2)
        self.assertIs(caught.exception, failure)
        self.assertEqual(len(calls), 1)


if __name__ == "__main__":
    unittest.main()
