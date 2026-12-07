import unittest
from worker import TransientFailure, process_one, process_batch
from worker.retry import run_with_retries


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

    async def test_attempt_limit_counts_total_invocations(self):
        calls = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise TransientFailure("temporary")

        with self.assertRaises(TransientFailure):
            await process_one(operation, max_attempts=2)
        self.assertEqual(calls, 2)

    async def test_exhaustion_raises_final_original_failure(self):
        failures = [TransientFailure("first"), TransientFailure("last")]
        calls = 0

        async def operation():
            nonlocal calls
            failure = failures[calls]
            calls += 1
            raise failure

        with self.assertRaises(TransientFailure) as raised:
            await run_with_retries(operation, max_attempts=2)
        self.assertIs(raised.exception, failures[-1])

    async def test_permanent_failure_is_not_retried(self):
        calls = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise RuntimeError("permanent")

        with self.assertRaisesRegex(RuntimeError, "permanent"):
            await process_one(operation, max_attempts=3)
        self.assertEqual(calls, 1)

    async def test_wait_runs_only_between_retryable_attempts(self):
        calls = 0
        waits = 0

        async def operation():
            nonlocal calls
            calls += 1
            if calls < 3:
                raise TransientFailure("temporary")
            return "done"

        async def wait():
            nonlocal waits
            waits += 1

        self.assertEqual(await process_one(operation, max_attempts=3, wait=wait), "done")
        self.assertEqual((calls, waits), (3, 2))

    async def test_invalid_attempt_limits_fail_before_operation(self):
        for value in (0, -1, True, 1.5, "2"):
            calls = 0

            async def operation():
                nonlocal calls
                calls += 1
                return "unexpected"

            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    await run_with_retries(operation, max_attempts=value)
                with self.assertRaises(ValueError):
                    await process_one(operation, max_attempts=value)
                with self.assertRaises(ValueError):
                    await process_batch([], max_attempts=value)
                self.assertEqual(calls, 0)

    async def test_batch_does_not_repeat_completed_items_after_failure(self):
        calls = [0, 0, 0]

        async def first():
            calls[0] += 1
            return "first"

        async def second():
            calls[1] += 1
            raise TransientFailure("temporary")

        async def third():
            calls[2] += 1
            return "third"

        with self.assertRaises(TransientFailure):
            await process_batch([first, second, third], max_attempts=2)
        self.assertEqual(calls, [1, 2, 0])

    async def test_batch_items_have_independent_attempt_budgets(self):
        calls = [0, 0]

        async def first():
            calls[0] += 1
            if calls[0] == 1:
                raise TransientFailure("retry first")
            return "first"

        async def second():
            calls[1] += 1
            if calls[1] == 1:
                raise TransientFailure("retry second")
            return "second"

        self.assertEqual(await process_batch([first, second], max_attempts=2), ["first", "second"])
        self.assertEqual(calls, [2, 2])

    async def test_cancellation_during_operation_propagates_without_retry(self):
        import asyncio

        calls = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise asyncio.CancelledError()

        with self.assertRaises(asyncio.CancelledError):
            await process_one(operation, max_attempts=3)
        self.assertEqual(calls, 1)

    async def test_cancellation_during_wait_propagates_without_another_attempt(self):
        import asyncio

        calls = 0
        waits = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise TransientFailure("temporary")

        async def wait():
            nonlocal waits
            waits += 1
            raise asyncio.CancelledError()

        with self.assertRaises(asyncio.CancelledError):
            await process_one(operation, max_attempts=3, wait=wait)
        self.assertEqual((calls, waits), (1, 1))
