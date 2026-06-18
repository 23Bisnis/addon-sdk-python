"""Retry a callable with exponential backoff. The per-attempt delay is capped
at max_delay (mirrors the TS SDK's MAX_RETRY_DELAY_MS = 30s) so a hostile or
buggy Retry-After cannot push the client into an unbounded sleep.
"""

import time
from typing import Callable, TypeVar

T = TypeVar("T")


def with_retry(
    fn: Callable[[], T],
    *,
    retries: int = 3,
    base_delay: float = 0.5,
    max_delay: float = 30.0,
    sleep: Callable[[float], None] | None = None,
) -> T:
    """Call fn, retrying on any exception up to `retries` times. Re-raises last."""
    sleep_fn = sleep or time.sleep
    attempt = 0
    while True:
        try:
            return fn()
        except Exception:
            if attempt >= retries:
                raise
            delay = min(base_delay * (2 ** attempt), max_delay)
            sleep_fn(delay)
            attempt += 1
