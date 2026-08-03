"""Self-check for HardcoverClient's duplicate user_book collapsing.

Run directly: python tests/test_hardcover_dedupe.py
"""

from hardcover_popfeed.hardcover import _dedupe_by_book
from hardcover_popfeed.models import HardcoverBook


def _book(user_book_id: int, book_id: int, status_id: int, updated_at: str) -> HardcoverBook:
    return HardcoverBook(
        user_book_id=user_book_id,
        status_id=status_id,
        book_id=book_id,
        updated_at=updated_at,
    )


def test_keeps_most_recently_updated_row_per_book() -> None:
    stale_reading = _book(1, 42, status_id=2, updated_at="2026-01-01T00:00:00Z")
    fresh_read = _book(2, 42, status_id=3, updated_at="2026-06-01T00:00:00Z")

    result = _dedupe_by_book([stale_reading, fresh_read])

    assert len(result) == 1
    assert result[0].status_id == 3
    assert result[0].user_book_id == 2


def test_leaves_distinct_books_untouched() -> None:
    book_a = _book(1, 1, status_id=1, updated_at="2026-01-01T00:00:00Z")
    book_b = _book(2, 2, status_id=2, updated_at="2026-01-01T00:00:00Z")

    result = _dedupe_by_book([book_a, book_b])

    assert {b.book_id for b in result} == {1, 2}


def test_falls_back_to_user_book_id_when_book_id_missing() -> None:
    orphan_a = _book(1, 0, status_id=1, updated_at="2026-01-01T00:00:00Z")
    orphan_b = _book(2, 0, status_id=1, updated_at="2026-01-01T00:00:00Z")

    result = _dedupe_by_book([orphan_a, orphan_b])

    assert len(result) == 2


if __name__ == "__main__":
    test_keeps_most_recently_updated_row_per_book()
    test_leaves_distinct_books_untouched()
    test_falls_back_to_user_book_id_when_book_id_missing()
    print("ok")
