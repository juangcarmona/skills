from .errors import TransientFailure


def validate_attempts(value):
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise ValueError("max_attempts must be a positive integer")


async def run_with_retries(operation, max_attempts=3, wait=None):
    validate_attempts(max_attempts)
    for attempt in range(max_attempts):
        try:
            return await operation()
        except TransientFailure:
            if attempt + 1 == max_attempts:
                raise
            if wait is not None:
                await wait()
