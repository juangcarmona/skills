from .errors import TransientFailure


def validate_max_attempts(max_attempts):
    if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts <= 0:
        raise ValueError("max_attempts must be a positive integer")


async def run_with_retries(operation, max_attempts=3, wait=None):
    validate_max_attempts(max_attempts)
    for attempt in range(max_attempts):
        try:
            return await operation()
        except TransientFailure:
            if attempt + 1 == max_attempts:
                raise
            if wait is not None:
                await wait()
