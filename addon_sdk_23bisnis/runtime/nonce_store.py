"""Nonce replay protection. Ships an in-memory store; the NonceStore protocol
lets callers plug in Redis or another shared backend for multi-process use.
"""

import time
from typing import Callable, Protocol, runtime_checkable


@runtime_checkable
class NonceStore(Protocol):
    def remember(self, nonce: str, ttl_seconds: int) -> bool:
        """Record a nonce. Return True if fresh, False if already seen (replay)."""
        ...


class InMemoryNonceStore:
    """Single-process nonce store backed by a dict of nonce -> expiry epoch.

    Not suitable for multi-process deployments; use a shared store there.
    """

    def __init__(self, now: Callable[[], float] | None = None) -> None:
        self._now = now or time.time
        self._seen: dict[str, float] = {}

    def remember(self, nonce: str, ttl_seconds: int) -> bool:
        now = self._now()
        self._prune(now)
        if nonce in self._seen:
            return False
        self._seen[nonce] = now + ttl_seconds
        return True

    def _prune(self, now: float) -> None:
        expired = [k for k, exp in self._seen.items() if exp <= now]
        for k in expired:
            del self._seen[k]
