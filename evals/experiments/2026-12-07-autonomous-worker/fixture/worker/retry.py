async def run_with_retries(operation, max_attempts=3, wait=None):
    attempt = 0
    while attempt <= max_attempts:
        try:
            return await operation()
        except Exception:
            attempt += 1
            if wait is not None:
                await wait()
    raise RuntimeError("attempts exhausted")
