class TemporaryFailure(Exception):
    pass


def retry(operation, retries):
    """Retry a transient failure at most retries additional times."""
    for _ in range(retries + 1):
        try:
            return operation()
        except TemporaryFailure:
            pass
