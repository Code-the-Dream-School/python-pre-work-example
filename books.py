"""Processing: pure functions that transform book data.

These functions take a list of book dicts and return new data. They never
fetch from the network and never print. Because they're "pure" (same input
-> same output, no side effects), they're the easiest part of the program
to reason about and to test.
"""

from collections import Counter


def filter_by_decade(books, decade):
    """Return only the books first published in the given decade.

    `decade` is the starting year, e.g. 1950 means 1950-1959. Books with no
    known year are skipped rather than crashing the comparison.
    """
    result = []
    for book in books:
        year = book["year"]
        if year is not None and decade <= year < decade + 10:
            result.append(book)
    return result


def sort_by_pages(books, longest_first=True):
    """Return the books sorted by page count.

    Books with no page count are pushed to the end so a missing value never
    masquerades as the shortest book.
    """
    # Using a sentinel keeps None out of the numeric comparison. -1 sorts
    # unknowns last when we reverse for longest-first.
    def page_key(book):
        return book["pages"] if book["pages"] is not None else -1

    return sorted(books, key=page_key, reverse=longest_first)


def summarize(books):
    """Build a small summary dict describing a collection of books.

    Returns keys: "count", "earliest", "latest", "longest", and
    "top_subjects" (a list of (subject, count) pairs). Handles missing
    years and page counts gracefully.
    """
    years = [b["year"] for b in books if b["year"] is not None]

    # max() would raise on an empty list, so guard first. Comparing None
    # against a page count would also raise, so filter those out too.
    books_with_pages = [b for b in books if b["pages"] is not None]
    longest = max(books_with_pages, key=lambda b: b["pages"], default=None)

    # Count subjects across every book, then keep the most common few.
    subject_counts = Counter()
    for book in books:
        subject_counts.update(book["subjects"])

    return {
        "count": len(books),
        "earliest": min(years) if years else None,
        "latest": max(years) if years else None,
        "longest": longest,
        "top_subjects": subject_counts.most_common(5),
    }
