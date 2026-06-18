"""HMAC-SHA256 signing, matching the Go backend's output format.

Output form is "hmac_sha256=<lowercase-hex>" — identical to pkg/addons/signing.
Comparison uses hmac.compare_digest for constant-time behavior.
"""

import hashlib
import hmac

_PREFIX = "hmac_sha256="


def sign_hmac(secret: str, message: bytes) -> str:
    """Return 'hmac_sha256=<hex>' for HMAC-SHA256(secret, message)."""
    mac = hmac.new(secret.encode(), message, hashlib.sha256)
    return _PREFIX + mac.hexdigest()


def constant_time_equal(a: str, b: str) -> bool:
    """Constant-time string compare (length-safe)."""
    return hmac.compare_digest(a, b)
