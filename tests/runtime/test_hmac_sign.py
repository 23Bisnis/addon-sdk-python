from addon_sdk_23bisnis.runtime.hmac_sign import sign_hmac, constant_time_equal


def test_sign_hmac_prefix_and_hex():
    sig = sign_hmac("secret", b"message")
    assert sig.startswith("hmac_sha256=")
    hexpart = sig[len("hmac_sha256="):]
    assert len(hexpart) == 64
    assert hexpart == hexpart.lower()
    int(hexpart, 16)


def test_sign_hmac_known_vector():
    import hmac, hashlib
    expected = "hmac_sha256=" + hmac.new(b"key", b"msg", hashlib.sha256).hexdigest()
    assert sign_hmac("key", b"msg") == expected


def test_constant_time_equal_true():
    assert constant_time_equal("abc", "abc") is True


def test_constant_time_equal_false():
    assert constant_time_equal("abc", "abd") is False


def test_constant_time_equal_length_mismatch():
    assert constant_time_equal("abc", "abcd") is False
