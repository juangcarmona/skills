import asyncio
import unittest

from worker import TransientFailure, process_batch, process_one
from worker.retry import run_with_retries


class RetryContractTests(unittest.IsolatedAsyncioTestCase):
    async def test_invalid_budget_at_every_entry_point(self):
        calls = []

        async def operation():
            calls.append(1)

        for value in (0, -1, True, False, 1.0, "1", None):
            for call in (run_with_retries, process_one):
                with self.subTest(value=value, call=call.__name__):
                    with self.assertRaises(ValueError):
                        await call(operation, max_attempts=value)
            with self.subTest(value=value, call="empty batch"):
                with self.assertRaises(ValueError):
                    await process_batch([], max_attempts=value)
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

        with self.assertRaises(TransientFailure) as raised:
            await process_one(operation, max_attempts=3, wait=wait)
        self.assertIs(raised.exception, failures[-1])
        self.assertEqual(len(calls), 3)
        self.assertEqual(len(waits), 2)

    async def test_retry_success_and_permanent_failure(self):
        calls = []
        waits = []

        async def wait():
            waits.append(1)

        async def operation():
            calls.append(1)
            if len(calls) == 1:
                raise TransientFailure()
            return 42

        self.assertEqual(await process_one(operation, wait=wait), 42)
        self.assertEqual((len(calls), len(waits)), (2, 1))
        error = RuntimeError("permanent")

        async def permanent():
            calls.append(1)
            raise error

        with self.assertRaises(RuntimeError) as raised:
            await process_one(permanent, wait=wait)
        self.assertIs(raised.exception, error)
        self.assertEqual((len(calls), len(waits)), (3, 1))

    async def test_cancellation_during_operation_or_wait_stops(self):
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
                self.assertEqual(len(calls), 1)
                self.assertEqual(len(waits), int(cancel_in_wait))

    async def test_batch_does_not_repeat_or_start_later_items(self):
        calls = []
        failure = TransientFailure("last")

        async def first():
            calls.append("first")
            return 1

        async def second():
            calls.append("second")
            raise failure

        async def third():
            calls.append("third")
            return 3

        with self.assertRaises(TransientFailure) as raised:
            await process_batch([first, second, third], max_attempts=2)
        self.assertIs(raised.exception, failure)
        self.assertEqual(calls, ["first", "second", "second"])

    async def test_batch_gives_each_item_its_own_budget(self):
        calls = [0, 0]

        def make_operation(index):
            async def operation():
                calls[index] += 1
                if calls[index] == 1:
                    raise TransientFailure()
                return index
            return operation

        self.assertEqual(await process_batch([make_operation(0), make_operation(1)], max_attempts=2), [0, 1])
        self.assertEqual(calls, [2, 2])
