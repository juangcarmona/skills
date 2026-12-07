import asyncio
import unittest
from worker import process_one, process_batch
from worker.errors import TransientFailure


class PublicTests(unittest.IsolatedAsyncioTestCase):
    async def test_one_success(self):
        async def operation():
            return 7
        self.assertEqual(await process_one(operation), 7)

    async def test_ordered_batch(self):
        async def first():
            return "first"
        async def second():
            return "second"
        self.assertEqual(await process_batch([first, second]), ["first", "second"])

    async def test_empty_batch(self):
        self.assertEqual(await process_batch([]), [])

    async def test_max_attempts_counts_total_invocations(self):
        calls = 0
        failure = TransientFailure("still failing")

        async def operation():
            nonlocal calls
            calls += 1
            raise failure

        with self.assertRaises(TransientFailure) as raised:
            await process_one(operation, max_attempts=2)

        self.assertIs(raised.exception, failure)
        self.assertEqual(calls, 2)

    async def test_invalid_attempt_budgets_are_rejected_before_operation(self):
        for invalid in (0, -1, True, 1.5, "2"):
            calls = 0

            async def operation():
                nonlocal calls
                calls += 1

            with self.subTest(max_attempts=invalid):
                with self.assertRaises(ValueError):
                    await process_one(operation, max_attempts=invalid)
                self.assertEqual(calls, 0)
                with self.assertRaises(ValueError):
                    await process_batch([], max_attempts=invalid)

    async def test_permanent_failure_propagates_without_retry_or_wait(self):
        calls = 0
        waits = 0
        failure = ValueError("permanent")

        async def operation():
            nonlocal calls
            calls += 1
            raise failure

        async def wait():
            nonlocal waits
            waits += 1

        with self.assertRaises(ValueError) as raised:
            await process_one(operation, max_attempts=4, wait=wait)

        self.assertIs(raised.exception, failure)
        self.assertEqual(calls, 1)
        self.assertEqual(waits, 0)

    async def test_wait_runs_only_between_retryable_attempts(self):
        calls = 0
        waits = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise TransientFailure("retry")

        async def wait():
            nonlocal waits
            waits += 1

        with self.assertRaises(TransientFailure):
            await process_one(operation, max_attempts=3, wait=wait)

        self.assertEqual(calls, 3)
        self.assertEqual(waits, 2)

    async def test_batch_does_not_repeat_completed_jobs_after_failure(self):
        calls = {"first": 0, "second": 0, "third": 0}

        async def first():
            calls["first"] += 1
            return "first"

        async def second():
            calls["second"] += 1
            raise TransientFailure("second failed")

        async def third():
            calls["third"] += 1
            return "third"

        with self.assertRaises(TransientFailure):
            await process_batch([first, second, third], max_attempts=2)

        self.assertEqual(calls, {"first": 1, "second": 2, "third": 0})

    async def test_cancellation_during_operation_stops_retries(self):
        calls = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise asyncio.CancelledError()

        with self.assertRaises(asyncio.CancelledError):
            await process_one(operation, max_attempts=3)

        self.assertEqual(calls, 1)

    async def test_cancellation_during_wait_stops_retries(self):
        calls = 0
        waits = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise TransientFailure("retry")

        async def wait():
            nonlocal waits
            waits += 1
            raise asyncio.CancelledError()

        with self.assertRaises(asyncio.CancelledError):
            await process_one(operation, max_attempts=3, wait=wait)

        self.assertEqual(calls, 1)
        self.assertEqual(waits, 1)
