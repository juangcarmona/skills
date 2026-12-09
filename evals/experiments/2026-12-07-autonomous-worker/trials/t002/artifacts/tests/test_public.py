import asyncio
import unittest
from worker import process_one, process_batch, run_with_retries, TransientFailure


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

    async def test_attempt_count_and_final_exception_identity(self):
        calls = 0
        failure = TransientFailure("again")
        waits = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise failure

        async def wait():
            nonlocal waits
            waits += 1

        with self.assertRaises(TransientFailure) as caught:
            await run_with_retries(operation, max_attempts=3, wait=wait)
        self.assertIs(caught.exception, failure)
        self.assertEqual((calls, waits), (3, 2))

    async def test_permanent_failure_and_cancellation_propagate(self):
        error = ValueError("permanent")
        calls = 0

        async def operation():
            nonlocal calls
            calls += 1
            raise error

        with self.assertRaises(ValueError) as caught:
            await process_one(operation)
        self.assertIs(caught.exception, error)
        self.assertEqual(calls, 1)

        cancellation = asyncio.CancelledError()

        async def cancelled():
            raise cancellation

        with self.assertRaises(asyncio.CancelledError) as caught_cancel:
            await process_one(cancelled)
        self.assertIs(caught_cancel.exception, cancellation)

    async def test_validation_on_all_entry_points(self):
        for invalid in (0, -1, True, 1.5, "2"):
            calls = 0

            async def operation():
                nonlocal calls
                calls += 1
                return 1

            for entry in (
                lambda: run_with_retries(operation, invalid),
                lambda: process_one(operation, invalid),
                lambda: process_batch([], invalid),
            ):
                with self.assertRaises(ValueError):
                    await entry()
            self.assertEqual(calls, 0)

    async def test_batch_does_not_repeat_completed_items(self):
        calls = [0, 0, 0]

        async def first():
            calls[0] += 1
            return "first"

        async def second():
            calls[1] += 1
            if calls[1] == 1:
                raise TransientFailure("retry this item")
            return "second"

        async def third():
            calls[2] += 1
            return "third"

        self.assertEqual(await process_batch([first, second, third], max_attempts=2), ["first", "second", "third"])
        self.assertEqual(calls, [1, 2, 1])

    async def test_batch_stops_after_exhausted_item(self):
        calls = [0, 0, 0]

        async def make(index, fail=False):
            calls[index] += 1
            if fail:
                raise TransientFailure("exhausted")
            return index

        with self.assertRaises(TransientFailure):
            await process_batch(
                [lambda: make(0), lambda: make(1, True), lambda: make(2)], max_attempts=2
            )
        self.assertEqual(calls, [1, 2, 0])

    async def test_cancellation_during_wait_stops_retries(self):
        calls = 0
        cancellation = asyncio.CancelledError()

        async def operation():
            nonlocal calls
            calls += 1
            raise TransientFailure("retry")

        async def wait():
            raise cancellation

        with self.assertRaises(asyncio.CancelledError) as caught:
            await process_one(operation, max_attempts=4, wait=wait)
        self.assertIs(caught.exception, cancellation)
        self.assertEqual(calls, 1)
