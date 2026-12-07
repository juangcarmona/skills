import unittest
import asyncio
from worker import process_one, process_batch
from worker.retry import run_with_retries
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

    async def test_attempt_limit_and_final_exception_identity(self):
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

    async def test_permanent_failure_is_not_retried(self):
        calls = 0
        waits = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise ValueError("permanent")

        async def wait():
            nonlocal waits
            waits += 1

        with self.assertRaisesRegex(ValueError, "permanent"):
            await run_with_retries(operation, max_attempts=4, wait=wait)
        self.assertEqual((calls, waits), (1, 0))

    async def test_wait_runs_only_between_retryable_attempts(self):
        calls = 0
        waits = 0

        async def operation():
            nonlocal calls
            calls += 1
            if calls < 3:
                raise TransientFailure()
            return "ok"

        async def wait():
            nonlocal waits
            waits += 1

        self.assertEqual(await process_one(operation, max_attempts=3, wait=wait), "ok")
        self.assertEqual((calls, waits), (3, 2))

    async def test_invalid_attempt_limits_rejected_at_each_entry_point(self):
        for value in (0, -1, True, 1.5, "2"):
            for entry_point, argument in (
                (run_with_retries, (lambda: None,)),
                (process_one, (lambda: None,)),
                (process_batch, ([],)),
            ):
                calls = 0

                async def operation():
                    nonlocal calls
                    calls += 1
                    return "unexpected"

                args = (operation,) if entry_point is not process_batch else argument
                with self.subTest(value=value, entry_point=entry_point.__name__):
                    with self.assertRaises(ValueError):
                        await entry_point(*args, max_attempts=value)
                    self.assertEqual(calls, 0)

    async def test_batch_does_not_repeat_completed_or_start_later_items(self):
        calls = [0, 0, 0]
        failure = TransientFailure("second exhausted")

        async def first():
            calls[0] += 1
            return "first"

        async def second():
            calls[1] += 1
            raise failure

        async def third():
            calls[2] += 1
            return "third"

        with self.assertRaises(TransientFailure) as raised:
            await process_batch([first, second, third], max_attempts=2)
        self.assertIs(raised.exception, failure)
        self.assertEqual(calls, [1, 2, 0])

    async def test_cancellation_during_operation_or_wait_stops_retries(self):
        operation_calls = 0

        async def cancelled_operation():
            nonlocal operation_calls
            operation_calls += 1
            raise asyncio.CancelledError()

        with self.assertRaises(asyncio.CancelledError):
            await process_one(cancelled_operation, max_attempts=3)
        self.assertEqual(operation_calls, 1)

        operation_calls = 0

        async def transient_operation():
            nonlocal operation_calls
            operation_calls += 1
            raise TransientFailure()

        async def cancelled_wait():
            raise asyncio.CancelledError()

        with self.assertRaises(asyncio.CancelledError):
            await process_one(transient_operation, max_attempts=3, wait=cancelled_wait)
        self.assertEqual(operation_calls, 1)
