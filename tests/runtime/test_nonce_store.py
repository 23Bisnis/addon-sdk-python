from addon_sdk_23bisnis.runtime.nonce_store import InMemoryNonceStore


def test_first_sight_is_fresh():
    store = InMemoryNonceStore()
    assert store.remember("n1", 600) is True


def test_replay_within_ttl_is_rejected():
    store = InMemoryNonceStore()
    assert store.remember("n1", 600) is True
    assert store.remember("n1", 600) is False


def test_distinct_nonces_independent():
    store = InMemoryNonceStore()
    assert store.remember("a", 600) is True
    assert store.remember("b", 600) is True


def test_nonce_expires_after_ttl():
    clock = {"t": 1000.0}
    store = InMemoryNonceStore(now=lambda: clock["t"])
    assert store.remember("n1", 600) is True
    clock["t"] = 1000.0 + 601
    assert store.remember("n1", 600) is True
