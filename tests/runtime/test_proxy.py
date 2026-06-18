import pytest
from addon_sdk_23bisnis.runtime.canonical import forward_canonical
from addon_sdk_23bisnis.runtime.hmac_sign import sign_hmac
from addon_sdk_23bisnis.runtime.nonce_store import InMemoryNonceStore
from addon_sdk_23bisnis.runtime.proxy import verify_proxy_request, TrustedIdentity
from addon_sdk_23bisnis.runtime.errors import SignatureError, SkewError

SECRET = "install_secret"
BODY = b'{"event":"x"}'
TS = "1700000000"
NONCE = "n-forward"
NOW = lambda: 1700000000.0


def _headers(body: bytes, tenant="5", install="9", reseller="7", user="3") -> dict[str, str]:
    sig = sign_hmac(SECRET, forward_canonical(TS, NONCE, tenant, install, reseller, user, body))
    return {
        "X-Platform-Signature": sig,
        "X-Platform-Timestamp": TS,
        "X-Platform-Nonce": NONCE,
        "X-Platform-Tenant-Id": tenant,
        "X-Platform-Install-Id": install,
        "X-Platform-Reseller-Id": reseller,
        "X-Platform-User-Id": user,
    }


def test_valid_forward_returns_identity():
    store = InMemoryNonceStore()
    ident = verify_proxy_request(secret=SECRET, body=BODY, headers=_headers(BODY),
                                 store=store, now=NOW)
    assert ident == TrustedIdentity(tenant_id=5, install_id=9, reseller_id=7, user_id=3)


def test_empty_identity_header_becomes_zero():
    store = InMemoryNonceStore()
    headers = _headers(BODY, reseller="")
    ident = verify_proxy_request(secret=SECRET, body=BODY, headers=headers,
                                 store=store, now=NOW)
    assert ident.reseller_id == 0


def test_tampered_identity_fails_signature():
    store = InMemoryNonceStore()
    headers = _headers(BODY)
    headers["X-Platform-Tenant-Id"] = "999"
    with pytest.raises(SignatureError):
        verify_proxy_request(secret=SECRET, body=BODY, headers=headers, store=store, now=NOW)


def test_absent_signing_headers_raise_skew():
    # With no signing headers at all, the empty-string timestamp fails the ^\d+$ guard
    store = InMemoryNonceStore()
    with pytest.raises(SkewError):
        verify_proxy_request(secret=SECRET, body=BODY, headers={}, store=store, now=NOW)
