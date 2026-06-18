import json
from pathlib import Path

from addon_sdk_23bisnis.runtime.canonical import shared_canonical, forward_canonical
from addon_sdk_23bisnis.runtime.hmac_sign import sign_hmac
from addon_sdk_23bisnis.runtime.iframe import verify_iframe_token

FIXTURES = json.loads((Path(__file__).parent / "fixtures.json").read_text())


def test_shared_canonical_signature_is_byte_identical():
    f = FIXTURES["shared"]
    sig = sign_hmac(f["Secret"], shared_canonical(f["Ts"], f["Nonce"], f["Body"].encode()))
    assert sig == f["Signature"]


def test_forward_canonical_signature_is_byte_identical():
    f = FIXTURES["forward"]
    sig = sign_hmac(
        f["Secret"],
        forward_canonical(f["Ts"], f["Nonce"], f["TenantID"], f["InstallID"],
                          f["ResellerID"], f["UserID"], f["Body"].encode()),
    )
    assert sig == f["Signature"]


def test_backend_issued_jwt_verifies():
    f = FIXTURES["jwt"]
    ctx = verify_iframe_token(token=f["Token"], secret=f["Secret"], addon_slug=f["Slug"])
    assert ctx.tenant_id == 5
    assert ctx.user_role == "owner"
