"""Self-check that Popfeed record identity is stable across ISBN churn.

Run directly: python tests/test_book_id_key.py
"""

from hardcover_popfeed.models import HardcoverBook
from hardcover_popfeed.popfeed import _book_id_key


def test_key_depends_only_on_book_id() -> None:
    book_v1 = HardcoverBook(
        user_book_id=1, status_id=2, book_id=2114801, isbn_13="9783596712489"
    )
    book_v2 = HardcoverBook(
        user_book_id=1, status_id=3, book_id=2114801, isbn_13="9798688591507"
    )

    assert _book_id_key(book_v1) == _book_id_key(book_v2) == "bk.2114801"


def test_different_books_get_different_keys() -> None:
    book_a = HardcoverBook(user_book_id=1, status_id=1, book_id=1)
    book_b = HardcoverBook(user_book_id=2, status_id=1, book_id=2)

    assert _book_id_key(book_a) != _book_id_key(book_b)


if __name__ == "__main__":
    test_key_depends_only_on_book_id()
    test_different_books_get_different_keys()
    print("ok")
