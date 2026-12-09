from .processor import process_one
from .retry import run_with_retries


async def process_batch(operations, max_attempts=3, wait=None):
    operations = list(operations)

    async def attempt_batch():
        results = []
        for operation in operations:
            results.append(await process_one(operation, max_attempts=max_attempts, wait=wait))
        return results

    return await run_with_retries(attempt_batch, max_attempts=max_attempts, wait=wait)
