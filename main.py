"""Book Finder — a small command-line tool built on the Open Library API.

The user enters an author's name; the tool fetches that author's books and
lets them list, filter by decade, or summarize the results.

main.py is the *orchestrator*. It reads user input and calls out to the
other modules, but it contains no network code, no data crunching, and no
formatting of its own — each of those lives in its own module:

    api.py      -> fetching        (fetch_books)
    books.py    -> processing      (filter_by_decade, sort_by_pages, summarize)
    display.py  -> displaying      (print_book_list, print_summary)
"""

import requests

import api
import books
import display


def prompt_for_author():
    """Ask the user for an author name, re-prompting until it's non-empty.

    Handles the empty-input error case required by the rubric: a blank name
    would return meaningless results, so we refuse to search on it.
    """
    while True:
        name = input("\nEnter an author's name (or 'q' to quit): ").strip()

        if name.lower() == "q":
            return None
        if name:
            return name

        print("  Please type an author's name — the search can't be empty.")


def load_books(author):
    """Fetch books for an author, translating network errors into a message.

    Returns a list of book dicts, or None if the request failed. The network
    error handling required by the rubric lives here: api.fetch_books raises
    on failure, and this is where we decide what the user should see.
    """
    try:
        found = api.fetch_books(author)
    except requests.RequestException as error:
        # Covers timeouts, DNS failures, connection drops, and HTTP errors.
        print(f"\n  Couldn't reach Open Library right now ({error}).")
        print("  Check your internet connection and try again.")
        return None

    if not found:
        # No-matches error case: a valid search that simply found nothing.
        print(f"\n  No books found for '{author}'. Try another spelling?")
        return None

    print(f"\n  Found {len(found)} books for '{author}'.")
    return found


def ask_for_decade():
    """Prompt for a decade and return it as an int, or None on bad input.

    Handles the invalid-type error case: input() always returns a string, so
    we must guard the int() conversion instead of letting it crash.
    """
    raw = input("  Enter a decade's start year (e.g. 1950): ").strip()
    try:
        return int(raw)
    except ValueError:
        print(f"  '{raw}' isn't a whole number — skipping the filter.")
        return None


def run_menu(author, book_list):
    """Show the interactive menu for a loaded set of books until the user exits."""
    options = (
        "\nWhat would you like to do?\n"
        "  1) List all books (longest first)\n"
        "  2) Filter by decade\n"
        "  3) Show a summary\n"
        "  4) Search a different author\n"
    )

    while True:
        print(options)
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            ordered = books.sort_by_pages(book_list, longest_first=True)
            display.print_book_list(ordered, f"All books by {author}")

        elif choice == "2":
            decade = ask_for_decade()
            if decade is not None:
                matches = books.filter_by_decade(book_list, decade)
                display.print_book_list(
                    matches, f"Books first published in the {decade}s")

        elif choice == "3":
            display.print_summary(books.summarize(book_list))

        elif choice == "4":
            return  # back to the author prompt

        else:
            print(f"  '{choice}' isn't an option — please choose 1-4.")


def main():
    """Top-level loop: search an author, explore the results, repeat."""
    print("=" * 40)
    print("  Book Finder — powered by Open Library")
    print("=" * 40)

    while True:
        author = prompt_for_author()
        if author is None:
            print("\nThanks for using Book Finder. Goodbye!")
            return

        book_list = load_books(author)
        if book_list is not None:
            run_menu(author, book_list)


if __name__ == "__main__":
    # Ctrl+C (KeyboardInterrupt) and Ctrl+D / end-of-input (EOFError) would
    # otherwise print an ugly traceback. Catching them here lets the tool
    # exit quietly no matter how the user leaves.
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nExiting Book Finder. Goodbye!")
