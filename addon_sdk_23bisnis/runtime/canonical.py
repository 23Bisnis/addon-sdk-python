"""Canonical message builders — the exact bytes the backend signs.

Ported from the TS SDK's canonical.ts. The newline separator is a single
0x0a byte; the body is appended as raw bytes and never re-encoded.
"""

_NL = b"\n"


def shared_canonical(ts: str, nonce: str, body: bytes) -> bytes:
    """ts \\n nonce \\n body — webhook / dispatch / callback."""
    return ts.encode() + _NL + nonce.encode() + _NL + body


def forward_canonical(
    ts: str,
    nonce: str,
    tenant_id: str,
    install_id: str,
    reseller_id: str,
    user_id: str,
    body: bytes,
) -> bytes:
    """ts \\n nonce \\n tenantID \\n installID \\n resellerID \\n userID \\n body — App Proxy."""
    return (
        ts.encode() + _NL
        + nonce.encode() + _NL
        + tenant_id.encode() + _NL
        + install_id.encode() + _NL
        + reseller_id.encode() + _NL
        + user_id.encode() + _NL
        + body
    )
