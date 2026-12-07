from .retry import _validate_max_attempts
from .processor import process_one


async def process_batch(operations, max_attempts=3, wait=None):
    _validate_max_attempts(max_attempts)
    operations = list(operations)
    results = []
    for operation in operations:
        results.append(await process_one(operation, max_attempts=max_attempts, wait=wait))
    return results
