import unittest
from worker import process_one, process_batch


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
