import jwt as pyjwt
import pytest
from addon_sdk_23bisnis.runtime.iframe import verify_iframe_token, IframeContext, ISSUER
from addon_sdk_23bisnis.runtime.errors import ExpiredError, AudienceError, SignatureError

SECRET = "install_secret"
SLUG = "my-addon"


def _token(**overrides) -> str:
    claims = {
        "iss": ISSUER,
        "aud": SLUG,
        "exp": 9999999999,
        "tenant_id": 5,
        "install_id": 9,
        "user_id": 3,
        "user_role": "owner",
        "page_id": "home",
        "context": None,
    }
    claims.update(overrides)
    return pyjwt.encode(claims, SECRET, algorithm="HS256")


def test_valid_token_returns_context():
    ctx = verify_iframe_token(token=_token(), secret=SECRET, addon_slug=SLUG)
    assert isinstance(ctx, IframeContext)
    assert ctx.tenant_id == 5
    assert ctx.user_role == "owner"
    assert ctx.page_id == "home"
    assert ctx.context is None


def test_expired_token_raises_expired():
    with pytest.raises(ExpiredError):
        verify_iframe_token(token=_token(exp=1), secret=SECRET, addon_slug=SLUG)


def test_wrong_audience_raises_audience():
    with pytest.raises(AudienceError):
        verify_iframe_token(token=_token(aud="other-addon"), secret=SECRET, addon_slug=SLUG)


def test_wrong_issuer_raises_signature():
    with pytest.raises(SignatureError):
        verify_iframe_token(token=_token(iss="evil.com"), secret=SECRET, addon_slug=SLUG)


def test_missing_exp_raises_signature():
    claims = {"iss": ISSUER, "aud": SLUG, "tenant_id": 5, "install_id": 9,
              "user_id": 3, "user_role": "owner", "page_id": "home", "context": None}
    token = pyjwt.encode(claims, SECRET, algorithm="HS256")
    with pytest.raises(SignatureError):
        verify_iframe_token(token=token, secret=SECRET, addon_slug=SLUG)


def test_bad_secret_raises_signature():
    with pytest.raises(SignatureError):
        verify_iframe_token(token=_token(), secret="wrong", addon_slug=SLUG)
