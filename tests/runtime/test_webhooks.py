import json
import pytest
from addon_sdk_23bisnis.runtime.canonical import shared_canonical
from addon_sdk_23bisnis.runtime.hmac_sign import sign_hmac
from addon_sdk_23bisnis.runtime.nonce_store import InMemoryNonceStore
from addon_sdk_23bisnis.runtime.webhooks import verify_webhook, WebhookEnvelope
from addon_sdk_23bisnis.runtime.errors import SignatureError

SECRET = "install_secret"
TS = "1700000000"
NONCE = "wh-1"
NOW = lambda: 1700000000.0

ENVELOPE = {
    "event_id": "evt_1",
    "event_type": "transaction.completed",
    "install_id": 9,
    "tenant_id": 5,
    "occurred_at": "2026-01-01T00:00:00Z",
    "payload": {"ref_id": "abc"},
}


def _headers(body: bytes) -> dict[str, str]:
    return {
        "X-Platform-Signature": sign_hmac(SECRET, shared_canonical(TS, NONCE, body)),
        "X-Platform-Timestamp": TS,
        "X-Platform-Nonce": NONCE,
    }


def test_valid_webhook_returns_typed_envelope():
    body = json.dumps(ENVELOPE).encode()
    store = InMemoryNonceStore()
    env = verify_webhook(secret=SECRET, raw_body=body, headers=_headers(body),
                         store=store, now=NOW)
    assert isinstance(env, WebhookEnvelope)
    assert env.event_id == "evt_1"
    assert env.event_type == "transaction.completed"
    assert env.install_id == 9
    assert env.tenant_id == 5
    assert env.payload == {"ref_id": "abc"}


def test_headers_are_case_insensitive():
    body = json.dumps(ENVELOPE).encode()
    h = _headers(body)
    lower = {k.lower(): v for k, v in h.items()}
    store = InMemoryNonceStore()
    env = verify_webhook(secret=SECRET, raw_body=body, headers=lower, store=store, now=NOW)
    assert env.event_id == "evt_1"


def test_missing_signature_header_raises():
    body = json.dumps(ENVELOPE).encode()
    h = _headers(body)
    del h["X-Platform-Signature"]
    store = InMemoryNonceStore()
    with pytest.raises(SignatureError):
        verify_webhook(secret=SECRET, raw_body=body, headers=h, store=store, now=NOW)


def test_missing_timestamp_header_raises():
    body = json.dumps(ENVELOPE).encode()
    h = _headers(body)
    del h["X-Platform-Timestamp"]
    store = InMemoryNonceStore()
    with pytest.raises(SignatureError):
        verify_webhook(secret=SECRET, raw_body=body, headers=h, store=store, now=NOW)


def test_missing_nonce_header_raises():
    body = json.dumps(ENVELOPE).encode()
    h = _headers(body)
    del h["X-Platform-Nonce"]
    store = InMemoryNonceStore()
    with pytest.raises(SignatureError):
        verify_webhook(secret=SECRET, raw_body=body, headers=h, store=store, now=NOW)
