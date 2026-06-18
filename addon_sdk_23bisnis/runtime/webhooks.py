"""Verify a webhook delivery and return its typed envelope.

WebhookEnvelope mirrors the spec's components.schemas.WebhookEnvelope exactly.
Dedupe on event_id downstream. The raw body bytes MUST be passed unmodified —
re-serialized JSON will not match the signature.
"""

import json
from dataclasses import dataclass
from typing import Any, Callable, Mapping

from .errors import SignatureError
from .nonce_store import NonceStore
from .verify import verify_signature


@dataclass(frozen=True)
class WebhookEnvelope:
    event_id: str
    event_type: str
    install_id: int
    tenant_id: int
    occurred_at: str
    payload: dict[str, Any]


def _header(headers: Mapping[str, str | None], name: str) -> str:
    value = headers.get(name)
    if value is None:
        value = headers.get(name.lower())
    if not value:
        raise SignatureError(f"missing required header {name}")
    return value


def verify_webhook(
    *,
    secret: str,
    raw_body: bytes,
    headers: Mapping[str, str | None],
    store: NonceStore,
    now: Callable[[], float] | None = None,
) -> WebhookEnvelope:
    """Verify signature headers over raw_body, then parse into WebhookEnvelope."""
    verify_signature(
        secret=secret,
        body=raw_body,
        signature=_header(headers, "X-Platform-Signature"),
        timestamp=_header(headers, "X-Platform-Timestamp"),
        nonce=_header(headers, "X-Platform-Nonce"),
        store=store,
        now=now,
    )
    data = json.loads(raw_body.decode())
    return WebhookEnvelope(
        event_id=data["event_id"],
        event_type=data["event_type"],
        install_id=data["install_id"],
        tenant_id=data["tenant_id"],
        occurred_at=data["occurred_at"],
        payload=data["payload"],
    )
