from addon_sdk_23bisnis.runtime.paginate import paginate


def test_paginate_single_short_page():
    pages = {0: [1, 2, 3]}
    def fetch(limit, offset):
        return pages.get(offset, [])
    assert list(paginate(fetch, limit=10)) == [1, 2, 3]


def test_paginate_multiple_pages():
    def fetch(limit, offset):
        data = [0, 1, 2, 3]
        return data[offset:offset + limit]
    assert list(paginate(fetch, limit=2)) == [0, 1, 2, 3]


def test_paginate_empty():
    def fetch(limit, offset):
        return []
    assert list(paginate(fetch, limit=5)) == []
