import pytest
from addon_sdk_23bisnis.runtime.canonical import shared_canonical
from addon_sdk_23bisnis.runtime.hmac_sign import sign_hmac
from addon_sdk_23bisnis.runtime.nonce_store import InMemoryNonceStore
from addon_sdk_23bisnis.runtime.verify import verify_signature
from addon_sdk_23bisnis.runtime.errors import SignatureError, SkewError, ReplayError

SECRET = "install_secret"
BODY = b'{"event":"x"}'
TS = "1700000000"
NONCE = "n-shared"
NOW = lambda: 1700000000.0


def _good_sig() -> str:
    return sign_hmac(SECRET, shared_canonical(TS, NONCE, BODY))


def test_valid_signature_passes():
    store = InMemoryNonceStore()
    verify_signature(secret=SECRET, body=BODY, signature=_good_sig(),
                     timestamp=TS, nonce=NONCE, store=store, now=NOW)


def test_malformed_timestamp_raises_skew():
    store = InMemoryNonceStore()
    with pytest.raises(SkewError):
        verify_signature(secret=SECRET, body=BODY, signature=_good_sig(),
                         timestamp="not-a-number", nonce=NONCE, store=store, now=NOW)


def test_skew_too_large_raises_skew():
    store = InMemoryNonceStore()
    far = lambda: 1700000000.0 + 400
    with pytest.raises(SkewError):
        verify_signature(secret=SECRET, body=BODY, signature=_good_sig(),
                         timestamp=TS, nonce=NONCE, store=store, now=far)


def test_bad_signature_raises_signature_error():
    store = InMemoryNonceStore()
    with pytest.raises(SignatureError):
        verify_signature(secret=SECRET, body=BODY, signature="hmac_sha256=00",
                         timestamp=TS, nonce=NONCE, store=store, now=NOW)


def test_replay_raises_replay_error():
    store = InMemoryNonceStore()
    sig = _good_sig()
    verify_signature(secret=SECRET, body=BODY, signature=sig,
                     timestamp=TS, nonce=NONCE, store=store, now=NOW)
    with pytest.raises(ReplayError):
        verify_signature(secret=SECRET, body=BODY, signature=sig,
                         timestamp=TS, nonce=NONCE, store=store, now=NOW)


def test_skew_at_boundary_passes():
    # exactly MAX_SKEW_SECONDS (300) away must still pass
    store = InMemoryNonceStore()
    at_edge = lambda: 1700000000.0 + 300
    verify_signature(secret=SECRET, body=BODY, signature=_good_sig(),
                     timestamp=TS, nonce=NONCE, store=store, now=at_edge)


def test_skew_just_past_boundary_raises():
    # 301 away must fail
    store = InMemoryNonceStore()
    just_past = lambda: 1700000000.0 + 301
    with pytest.raises(SkewError):
        verify_signature(secret=SECRET, body=BODY, signature=_good_sig(),
                         timestamp=TS, nonce=NONCE, store=store, now=just_past)
