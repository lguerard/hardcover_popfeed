"""Self-check for the currently-reading -> read promotion heuristic.

Run directly: python tests/test_is_book_complete.py
"""

from hardcover_popfeed.models import HardcoverBook, HardcoverBookRead
from hardcover_popfeed.popfeed import _is_book_complete


def _book(pages: int | None, read: HardcoverBookRead | None) -> HardcoverBook:
    return HardcoverBook(
        user_book_id=1,
        status_id=2,
        book_id=1,
        pages=pages,
        latest_read=read,
    )


def test_finished_at_wins_even_without_page_progress() -> None:
    # Audiobook-style edition: no progress_pages/pages tracked at all.
    book = _book(
        pages=None,
        read=HardcoverBookRead(progress_pages=None, finished_at="2026-08-01T00:00:00Z"),
    )
    assert _is_book_complete(book) is True


def test_falls_back_to_page_progress_when_not_finished() -> None:
    book = _book(
        pages=300,
        read=HardcoverBookRead(progress_pages=300, finished_at=None),
    )
    assert _is_book_complete(book) is True


def test_incomplete_when_neither_signal_present() -> None:
    book = _book(
        pages=300,
        read=HardcoverBookRead(progress_pages=150, finished_at=None),
    )
    assert _is_book_complete(book) is False


def test_no_read_session_is_incomplete() -> None:
    book = _book(pages=300, read=None)
    assert _is_book_complete(book) is False


if __name__ == "__main__":
    test_finished_at_wins_even_without_page_progress()
    test_falls_back_to_page_progress_when_not_finished()
    test_incomplete_when_neither_signal_present()
    test_no_read_session_is_incomplete()
    print("ok")
