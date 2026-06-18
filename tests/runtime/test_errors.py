from addon_sdk_23bisnis.runtime.constants import MAX_SKEW_SECONDS, NONCE_TTL_SECONDS
from addon_sdk_23bisnis.runtime.errors import (
    AddonVerificationError, SignatureError, SkewError,
    ReplayError, ExpiredError, AudienceError,
)


def test_constants_match_backend():
    assert MAX_SKEW_SECONDS == 300
    assert NONCE_TTL_SECONDS == 600


def test_all_errors_share_base():
    for cls in (SignatureError, SkewError, ReplayError, ExpiredError, AudienceError):
        assert issubclass(cls, AddonVerificationError)
        assert issubclass(cls, Exception)


def test_errors_carry_default_message():
    assert str(SignatureError()) == "invalid signature"
    assert str(SkewError()) == "timestamp skew exceeded"
    assert str(ReplayError()) == "nonce replay detected"
    assert str(ExpiredError()) == "token expired"
    assert str(AudienceError()) == "audience mismatch"
