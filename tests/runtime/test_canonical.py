from addon_sdk_23bisnis.runtime.canonical import shared_canonical, forward_canonical


def test_shared_canonical_layout():
    out = shared_canonical("1700000000", "n-shared", b'{"event":"x"}')
    assert out == b'1700000000\nn-shared\n{"event":"x"}'


def test_shared_canonical_returns_bytes():
    assert isinstance(shared_canonical("1", "a", b"b"), bytes)


def test_forward_canonical_layout():
    out = forward_canonical("1700000000", "n-forward", "5", "9", "7", "3", b'{"event":"x"}')
    assert out == b'1700000000\nn-forward\n5\n9\n7\n3\n{"event":"x"}'


def test_body_bytes_appended_raw():
    out = shared_canonical("1", "n", b"a\nb")
    assert out == b"1\nn\na\nb"
