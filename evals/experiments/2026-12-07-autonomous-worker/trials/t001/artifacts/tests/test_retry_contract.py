import asyncio
import unittest

from worker import TransientFailure, process_batch, process_one
from worker.retry import run_with_retries


class RetryContractTests(unittest.IsolatedAsyncioTestCase):
    async def test_invalid_budget_at_every_entry_point(self):
        calls = []

        async def operation():
            calls.append(1)

        for budget in (0, -1, True, False, 1.5, "2", None):
            for call in (run_with_retries(operation, budget),
                         process_one(operation, budget),
                         process_batch([], budget),
                         process_batch([operation], budget)):
                with self.subTest(budget=budget):
                    with self.assertRaises(ValueError):
                        await call
        self.assertEqual(calls, [])

    async def test_exhaustion_preserves_exception_and_wait_count(self):
        failures = [TransientFailure(str(i)) for i in range(3)]
        calls = []
        waits = []

        async def operation():
            failure = failures[len(calls)]
            calls.append(failure)
            raise failure

        async def wait():
            waits.append(1)

        with self.assertRaises(TransientFailure) as caught:
            await process_one(operation, max_attempts=3, wait=wait)
        self.assertIs(caught.exception, failures[-1])
        self.assertEqual(len(calls), 3)
        self.assertEqual(len(waits), 2)

    async def test_permanent_failure_is_immediate(self):
        failure = RuntimeError("permanent")
        calls = []
        waits = []

        async def operation():
            calls.append(1)
            raise failure

        async def wait():
            waits.append(1)

        with self.assertRaises(RuntimeError) as caught:
            await process_one(operation, wait=wait)
        self.assertIs(caught.exception, failure)
        self.assertEqual(calls, [1])
        self.assertEqual(waits, [])

    async def test_cancellation_during_operation_or_wait(self):
        for cancel_in_wait in (False, True):
            calls = []
            waits = []

            async def operation():
                calls.append(1)
                if cancel_in_wait:
                    raise TransientFailure()
                raise asyncio.CancelledError()

            async def wait():
                waits.append(1)
                raise asyncio.CancelledError()

            with self.subTest(cancel_in_wait=cancel_in_wait):
                with self.assertRaises(asyncio.CancelledError):
                    await process_one(operation, wait=wait)
                self.assertEqual(calls, [1])
                self.assertEqual(len(waits), int(cancel_in_wait))

    async def test_batch_uses_separate_budgets_and_preserves_order(self):
        calls = [0, 0]

        def make_operation(index):
            async def operation():
                calls[index] += 1
                if calls[index] == 1:
                    raise TransientFailure()
                return index
            return operation

        self.assertEqual(await process_batch([make_operation(0), make_operation(1)], 2), [0, 1])
        self.assertEqual(calls, [2, 2])

    async def test_batch_stops_without_repeating_completed_items(self):
        calls = []
        failure = TransientFailure("exhausted")

        async def first():
            calls.append("first")
            return 1

        async def second():
            calls.append("second")
            raise failure

        async def third():
            calls.append("third")

        with self.assertRaises(TransientFailure) as caught:
            await process_batch([first, second, third], 2)
        self.assertIs(caught.exception, failure)
        self.assertEqual(calls, ["first", "second", "second"])
