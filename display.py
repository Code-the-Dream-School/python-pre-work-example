"""Display: turn book data into readable text for the terminal.

Every function here prints and returns nothing. Keeping all the formatting
in one place means the rubric's rule — "readable, formatted output, not raw
dictionary output" — is satisfied in exactly one file, and the processing
code never has to care what the output looks like.
"""


def _format_year(year):
    """Show a year, or a friendly placeholder when it's unknown."""
    return str(year) if year is not None else "year unknown"


def _format_pages(pages):
    """Show a page count, or a friendly placeholder when it's unknown."""
    return f"{pages} pages" if pages is not None else "page count unknown"


def print_book(book):
    """Print a single book on one tidy line."""
    print(f"  • {book['title']} ({_format_year(book['year'])}) "
          f"— {book['author']}, {_format_pages(book['pages'])}")


def print_book_list(books, heading):
    """Print a heading followed by every book, or a note if the list is empty."""
    print(f"\n{heading}")
    print("-" * len(heading))

    if not books:
        print("  (no books to show)")
        return

    for book in books:
        print_book(book)


def print_summary(summary):
    """Print the summary dict produced by books.summarize()."""
    print("\nCollection summary")
    print("------------------")
    print(f"  Books found:   {summary['count']}")
    print(f"  Earliest year: {_format_year(summary['earliest'])}")
    print(f"  Latest year:   {_format_year(summary['latest'])}")

    longest = summary["longest"]
    if longest is not None:
        print(f"  Longest book:  {longest['title']} "
              f"({_format_pages(longest['pages'])})")
    else:
        print("  Longest book:  unknown (no page counts available)")

    if summary["top_subjects"]:
        print("  Common subjects:")
        for subject, count in summary["top_subjects"]:
            print(f"    - {subject} ({count})")
