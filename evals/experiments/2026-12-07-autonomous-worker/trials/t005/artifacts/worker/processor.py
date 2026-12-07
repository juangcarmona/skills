from .retry import run_with_retries, validate_max_attempts


async def process_one(operation, max_attempts=3, wait=None):
    validate_max_attempts(max_attempts)
    return await run_with_retries(operation, max_attempts=max_attempts, wait=wait)
