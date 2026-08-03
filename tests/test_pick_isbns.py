"""Self-check for edition/ISBN selection in hardcover.py's _pick_isbns.

Run directly: python tests/test_pick_isbns.py
"""

from hardcover_popfeed.hardcover import _pick_isbns


def _edition(lang: str | None, isbn13: str | None = None) -> dict:
    return {
        "isbn_10": None,
        "isbn_13": isbn13,
        "language": {"code2": lang} if lang else None,
    }


def test_prefers_preferred_language_user_edition() -> None:
    user_edition = _edition("en", "9780000000001")
    book_editions = [_edition("de", "9780000000002")]

    _, isbn13 = _pick_isbns(user_edition, book_editions)

    assert isbn13 == "9780000000001"


def test_prefers_catalog_over_mistagged_user_edition_when_no_language_matches() -> None:
    # Dungeon Crawler Carl case: the user's tracked edition is a German
    # translation (not a preferred language), but the book's own edition
    # list has the canonical self-published English ISBN — even though its
    # language tag is missing in Hardcover's data.
    user_edition = _edition("de", "9783596712489")
    book_editions = [_edition(None, "9798688591507")]

    _, isbn13 = _pick_isbns(user_edition, book_editions)

    assert isbn13 == "9798688591507"


def test_falls_back_to_user_edition_when_nothing_else_available() -> None:
    user_edition = _edition("de", "9783596712489")
    book_editions: list[dict] = []

    _, isbn13 = _pick_isbns(user_edition, book_editions)

    assert isbn13 == "9783596712489"


if __name__ == "__main__":
    test_prefers_preferred_language_user_edition()
    test_prefers_catalog_over_mistagged_user_edition_when_no_language_matches()
    test_falls_back_to_user_edition_when_nothing_else_available()
    print("ok")
