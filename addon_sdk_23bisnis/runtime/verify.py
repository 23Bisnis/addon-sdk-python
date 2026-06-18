"""Verify a shared-canonical signed request (webhook / dispatch / callback).

Check order mirrors the TS SDK's verify.ts:
  1. strict timestamp format guard
  2. clock-skew check
  3. constant-time HMAC compare
  4. nonce replay check
`now` returns seconds-epoch (injectable for tests).
"""

import re
import time
from typing import Callable

from .canonical import shared_canonical
from .constants import MAX_SKEW_SECONDS, NONCE_TTL_SECONDS
from .errors import ReplayError, SignatureError, SkewError
from .hmac_sign import constant_time_equal, sign_hmac
from .nonce_store import NonceStore

_DIGITS = re.compile(r"^\d+$")


def verify_signature(
    *,
    secret: str,
    body: bytes,
    signature: str,
    timestamp: str,
    nonce: str,
    store: NonceStore,
    now: Callable[[], float] | None = None,
) -> None:
    """Verify a signed request. Raises on any failure; returns None on success."""
    now_fn = now or time.time
    if not _DIGITS.match(timestamp):
        raise SkewError("malformed timestamp")
    ts_int = int(timestamp)
    if abs(int(now_fn()) - ts_int) > MAX_SKEW_SECONDS:
        raise SkewError()

    expected = sign_hmac(secret, shared_canonical(timestamp, nonce, body))
    if not constant_time_equal(expected, signature):
        raise SignatureError()

    if not store.remember(nonce, NONCE_TTL_SECONDS):
        raise ReplayError()
