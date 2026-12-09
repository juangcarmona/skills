from .retry import run_with_retries


async def process_one(operation, max_attempts=3, wait=None):
    return await run_with_retries(operation, max_attempts=max_attempts, wait=wait)
