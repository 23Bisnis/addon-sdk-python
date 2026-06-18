# 23bisnis-addon-sdk

Official Python SDK for building [23bisnis](https://23bisnis.com) addons.

```bash
pip install 23bisnis-addon-sdk
```

## What's in here

- A typed REST client for the addons developer API (generated from the public
  OpenAPI spec).
- Helpers to verify inbound requests from the platform — all pure-sync, no I/O:
  - `verify_webhook` — verify a webhook delivery, get a typed `WebhookEnvelope`.
  - `verify_proxy_request` — verify a storefront App Proxy forward, get a
    trusted identity.
  - `verify_iframe_token` — verify the admin-UI context JWT, get typed context.

## Verifying a webhook

```python
from addon_sdk_23bisnis import verify_webhook, InMemoryNonceStore

store = InMemoryNonceStore()  # use a shared store (e.g. Redis) in production

def handle(request):
    envelope = verify_webhook(
        secret=INSTALL_SIGNING_SECRET,
        raw_body=request.get_data(),      # RAW bytes — do not re-serialize
        headers=dict(request.headers),
        store=store,
    )
    if envelope.event_type == "transaction.completed":
        ...  # dedupe on envelope.event_id
```

## Verifying an App Proxy forward

```python
from addon_sdk_23bisnis import verify_proxy_request, InMemoryNonceStore

store = InMemoryNonceStore()

identity = verify_proxy_request(
    secret=INSTALL_SIGNING_SECRET,
    body=request.get_data(),
    headers=dict(request.headers),
    store=store,
)
# identity.tenant_id / install_id / reseller_id / user_id are trustworthy
```

## Verifying the admin-UI iframe token

```python
from addon_sdk_23bisnis import verify_iframe_token

ctx = verify_iframe_token(
    token=token_from_query,
    secret=INSTALL_SIGNING_SECRET,
    addon_slug="my-addon",
)
# ctx.tenant_id, ctx.user_role, ctx.page_id, ...
```

## Errors

All verification failures raise a subclass of `AddonVerificationError`:
`SignatureError`, `SkewError`, `ReplayError`, `ExpiredError`, `AudienceError`.
Return HTTP 401 on any of them.

## Async

The REST client supports both sync and async (httpx). The `verify_*` helpers
are synchronous and safe to call from either.

## Contributing

The REST client under `addon_sdk_23bisnis/generated/` is generated from
`specs/addons-v2.openapi.yaml` by `openapi-python-client` and is **not**
hand-edited — regenerate it rather than editing files there directly. The spec
is the source of truth for the REST surface.

## Status

Pre-release (`0.1.0`). The API may change before `1.0`.

## License

MIT.
