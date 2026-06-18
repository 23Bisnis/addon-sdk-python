"""Offset-based pagination over a page-fetching callable.

The fetcher receives (limit, offset) and returns a list of items for that page.
Iteration stops when a page returns fewer than `limit` items.
"""

from typing import Callable, Iterator, TypeVar

T = TypeVar("T")


def paginate(
    fetch_page: Callable[[int, int], list[T]],
    *,
    limit: int = 50,
) -> Iterator[T]:
    """Yield items across pages until a short (or empty) page ends iteration."""
    offset = 0
    while True:
        page = fetch_page(limit, offset)
        for item in page:
            yield item
        if len(page) < limit:
            return
        offset += limit
