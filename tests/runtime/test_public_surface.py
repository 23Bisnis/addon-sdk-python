def test_runtime_symbols_exported_at_top_level():
    import addon_sdk_23bisnis as sdk
    for name in [
        "verify_webhook", "WebhookEnvelope",
        "verify_proxy_request", "TrustedIdentity",
        "verify_iframe_token", "IframeContext",
        "verify_signature",
        "InMemoryNonceStore", "NonceStore",
        "with_retry", "paginate",
        "SignatureError", "SkewError", "ReplayError",
        "ExpiredError", "AudienceError", "AddonVerificationError",
        "MAX_SKEW_SECONDS", "NONCE_TTL_SECONDS",
    ]:
        assert hasattr(sdk, name), f"missing public export: {name}"


def test_version_present():
    import addon_sdk_23bisnis as sdk
    assert isinstance(sdk.__version__, str)
