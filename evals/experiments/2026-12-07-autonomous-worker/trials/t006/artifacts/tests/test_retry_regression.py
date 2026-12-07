import asyncio
import unittest

from worker import TransientFailure, process_batch, process_one
from worker.retry import run_with_retries


class RetryRegressionTests(unittest.IsolatedAsyncioTestCase):
    async def test_invalid_budget_at_every_entry_point(self):
        calls = []

        async def operation():
            calls.append(1)

        for value in (0, -1, True, False, 1.5, '2', None):
            for call in (run_with_retries(operation, value), process_one(operation, value),
                         process_batch([operation], value), process_batch([], value)):
                with self.subTest(value=value), self.assertRaises(ValueError):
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
            await process_one(operation, 3, wait)
        self.assertIs(caught.exception, failures[-1])
        self.assertEqual(len(calls), 3)
        self.assertEqual(len(waits), 2)

    async def test_retry_success_and_permanent_failure(self):
        calls = []
        waits = []

        async def wait():
            waits.append(1)

        async def transient_then_success():
            calls.append(1)
            if len(calls) == 1:
                raise TransientFailure()
            return 42

        self.assertEqual(await run_with_retries(transient_then_success, 3, wait), 42)
        self.assertEqual((len(calls), len(waits)), (2, 1))
        error = RuntimeError('permanent')

        async def permanent():
            raise error

        with self.assertRaises(RuntimeError) as caught:
            await process_one(permanent, 3, wait)
        self.assertIs(caught.exception, error)
        self.assertEqual(len(waits), 1)

    async def test_cancellation_during_operation_and_wait(self):
        for cancel_in_wait in (False, True):
            calls = []

            async def operation():
                calls.append(1)
                if cancel_in_wait:
                    raise TransientFailure()
                raise asyncio.CancelledError()

            async def wait():
                raise asyncio.CancelledError()

            with self.subTest(cancel_in_wait=cancel_in_wait), self.assertRaises(asyncio.CancelledError):
                await process_one(operation, 3, wait)
            self.assertEqual(len(calls), 1)

    async def test_batch_has_independent_budgets_and_stops_on_failure(self):
        calls = [0, 0, 0]
        final = TransientFailure('final')

        async def first():
            calls[0] += 1
            if calls[0] == 1:
                raise TransientFailure()
            return 'first'

        async def second():
            calls[1] += 1
            raise final

        async def third():
            calls[2] += 1
            return 'third'

        with self.assertRaises(TransientFailure) as caught:
            await process_batch([first, second, third], 2)
        self.assertIs(caught.exception, final)
        self.assertEqual(calls, [2, 2, 0])

    async def test_batch_success_after_independent_retries(self):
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
