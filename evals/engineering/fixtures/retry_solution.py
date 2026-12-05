"""Curated solution for checking the evaluation fixture, not a model output."""

class TemporaryFailure(Exception):
    pass


def retry(operation, retries):
    """Retry transient failures and preserve the final failure on exhaustion."""
    for attempt in range(retries + 1):
        try:
            return operation()
        except TemporaryFailure:
            if attempt == retries:
                raise
