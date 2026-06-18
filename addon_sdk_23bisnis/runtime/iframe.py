"""Verify the HS256 admin-UI context JWT and return typed context.

Pins issuer and audience, requires exp. Ported from the TS SDK's iframe.ts.
PyJWT exceptions are mapped to the SDK's verification taxonomy.
"""

from dataclasses import dataclass
from typing import Any

import jwt as pyjwt

from .errors import AudienceError, ExpiredError, SignatureError

ISSUER = "23bisnis.com"


@dataclass(frozen=True)
class IframeContext:
    tenant_id: int
    install_id: int
    user_id: int
    user_role: str
    page_id: str
    context: dict[str, Any] | None


def verify_iframe_token(*, token: str, secret: str, addon_slug: str) -> IframeContext:
    """Verify the iframe context JWT. Raises on any validation failure."""
    try:
        payload = pyjwt.decode(  # type: ignore[reportUnknownMemberType]
            token,
            secret,
            algorithms=["HS256"],
            issuer=ISSUER,
            audience=addon_slug,
            options={"require": ["exp"]},
        )
    except pyjwt.ExpiredSignatureError:
        raise ExpiredError() from None
    except pyjwt.InvalidAudienceError:
        raise AudienceError() from None
    except pyjwt.PyJWTError as err:
        raise SignatureError(str(err)) from None

    return IframeContext(
        tenant_id=int(payload["tenant_id"]),
        install_id=int(payload["install_id"]),
        user_id=int(payload["user_id"]),
        user_role=str(payload["user_role"]),
        page_id=str(payload["page_id"]),
        context=payload.get("context"),
    )
