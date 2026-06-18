import pytest
from addon_sdk_23bisnis.runtime.retry import with_retry


def test_returns_on_first_success():
    calls = {"n": 0}
    def fn():
        calls["n"] += 1
        return "ok"
    assert with_retry(fn, retries=3, sleep=lambda _: None) == "ok"
    assert calls["n"] == 1


def test_retries_then_succeeds():
    calls = {"n": 0}
    def fn():
        calls["n"] += 1
        if calls["n"] < 3:
            raise RuntimeError("transient")
        return "ok"
    assert with_retry(fn, retries=5, sleep=lambda _: None) == "ok"
    assert calls["n"] == 3


def test_exhausts_and_reraises():
    def fn():
        raise RuntimeError("always")
    with pytest.raises(RuntimeError, match="always"):
        with_retry(fn, retries=2, sleep=lambda _: None)


def test_delay_is_capped():
    delays: list[float] = []
    def fn():
        raise RuntimeError("x")
    with pytest.raises(RuntimeError):
        with_retry(fn, retries=10, base_delay=10.0, max_delay=30.0,
                   sleep=lambda d: delays.append(d))
    assert all(d <= 30.0 for d in delays)
    assert max(delays) == 30.0
