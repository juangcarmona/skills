import asyncio
import unittest

from worker import TransientFailure, process_batch, process_one
from worker.retry import run_with_retries


class RetryTests(unittest.IsolatedAsyncioTestCase):
    async def test_invalid_budget_at_every_entry_point(self):
        calls = []

        async def operation():
            calls.append(1)

        for value in (0, -1, True, False, 1.0, "1", None):
            for entry, operations in ((run_with_retries, operation), (process_one, operation),
                                      (process_batch, []), (process_batch, [operation])):
                with self.subTest(value=value, entry=entry, operations=operations):
                    with self.assertRaises(ValueError):
                        await entry(operations, max_attempts=value)
        self.assertEqual(calls, [])

    async def test_exhaustion_preserves_exception_and_wait_count(self):
        errors = [TransientFailure(str(i)) for i in range(3)]
        calls = []
        waits = []

        async def operation():
            calls.append(1)
            raise errors[len(calls) - 1]

        async def wait():
            waits.append(1)

        with self.assertRaises(TransientFailure) as caught:
            await process_one(operation, max_attempts=3, wait=wait)
        self.assertIs(caught.exception, errors[-1])
        self.assertEqual(len(calls), 3)
        self.assertEqual(len(waits), 2)

    async def test_permanent_failure_is_immediate(self):
        error = RuntimeError("permanent")
        calls = []

        async def operation():
            calls.append("operation")
            raise error

        async def wait():
            calls.append("wait")

        with self.assertRaises(RuntimeError) as caught:
            await process_one(operation, wait=wait)
        self.assertIs(caught.exception, error)
        self.assertEqual(calls, ["operation"])

    async def test_cancellation_during_operation_or_wait(self):
        for during_wait in (False, True):
            calls = []

            async def operation():
                calls.append("operation")
                if during_wait:
                    raise TransientFailure()
                raise asyncio.CancelledError()

            async def wait():
                calls.append("wait")
                raise asyncio.CancelledError()

            with self.assertRaises(asyncio.CancelledError):
                await process_one(operation, wait=wait)
            self.assertEqual(calls, ["operation", "wait"] if during_wait else ["operation"])

    async def test_batch_uses_separate_budgets_and_stops_on_failure(self):
        calls = []
        counts = [0, 0, 0]
        failure = TransientFailure("last")

        def make_operation(index):
            async def operation():
                calls.append(index)
                counts[index] += 1
                if index == 0 and counts[index] == 1:
                    raise TransientFailure("temporary")
                if index == 1:
                    raise failure
                return index
            return operation

        operations = [make_operation(i) for i in range(3)]
        with self.assertRaises(TransientFailure) as caught:
            await process_batch(operations, max_attempts=2)
        self.assertIs(caught.exception, failure)
        self.assertEqual(calls, [0, 0, 1, 1])

    async def test_batch_results_after_retries(self):
        counts = [0, 0]

        def make_operation(index):
            async def operation():
                counts[index] += 1
                if counts[index] == 1:
                    raise TransientFailure()
                return index
            return operation

        self.assertEqual(await process_batch([make_operation(0), make_operation(1)], 2), [0, 1])
        self.assertEqual(counts, [2, 2])
