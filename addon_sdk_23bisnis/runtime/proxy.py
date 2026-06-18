"""Verify an App Proxy forward request.

The identity headers (tenant/install/reseller/user) are folded into the signed
bytes, so a valid signature makes the returned TrustedIdentity trustworthy.
Ported from the TS SDK's proxy.ts.
"""

import re
import time
from dataclasses import dataclass
from typing import Callable, Mapping

from .canonical import forward_canonical
from .constants import MAX_SKEW_SECONDS, NONCE_TTL_SECONDS
from .errors import ReplayError, SignatureError, SkewError
from .hmac_sign import constant_time_equal, sign_hmac
from .nonce_store import NonceStore

_DIGITS = re.compile(r"^\d+$")


@dataclass(frozen=True)
class TrustedIdentity:
    tenant_id: int
    install_id: int
    reseller_id: int
    user_id: int


def _h(headers: Mapping[str, str | None], name: str) -> str:
    return headers.get(name) or headers.get(name.lower()) or ""


def _n(value: str) -> int:
    return 0 if value == "" else int(value)


def verify_proxy_request(
    *,
    secret: str,
    body: bytes,
    headers: Mapping[str, str | None],
    store: NonceStore,
    now: Callable[[], float] | None = None,
) -> TrustedIdentity:
    """Verify forward signature; return the trusted identity it commits to."""
    now_fn = now or time.time
    sig = _h(headers, "X-Platform-Signature")
    ts = _h(headers, "X-Platform-Timestamp")
    nonce = _h(headers, "X-Platform-Nonce")
    tenant = _h(headers, "X-Platform-Tenant-Id")
    install = _h(headers, "X-Platform-Install-Id")
    reseller = _h(headers, "X-Platform-Reseller-Id")
    user = _h(headers, "X-Platform-User-Id")

    if not _DIGITS.match(ts):
        raise SkewError("malformed timestamp")
    if abs(now_fn() - int(ts)) > MAX_SKEW_SECONDS:
        raise SkewError()

    expected = sign_hmac(secret, forward_canonical(ts, nonce, tenant, install, reseller, user, body))
    if not constant_time_equal(expected, sig):
        raise SignatureError()

    if not store.remember(nonce, NONCE_TTL_SECONDS):
        raise ReplayError()

    return TrustedIdentity(
        tenant_id=_n(tenant),
        install_id=_n(install),
        reseller_id=_n(reseller),
        user_id=_n(user),
    )
