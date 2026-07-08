"""API integration: fetch book data from the Open Library Search API.

This module has one job — talk to the network and hand back clean Python
data. Nothing in here knows about menus, printing, or user input. Keeping
the network code isolated means the rest of the program can be tested and
reasoned about without ever making a real request.
"""

import requests

# The Open Library search endpoint. It's free and needs no API key.
# We pass `fields=` so the API only sends the columns we actually use,
# which keeps the response small and predictable.
SEARCH_URL = "https://openlibrary.org/search.json"
FIELDS = "title,author_name,first_publish_year,number_of_pages_median,subject"

# How many results to ask for. The API can return thousands; we cap it so
# the tool stays responsive and the output stays readable.
RESULT_LIMIT = 50


def fetch_books(author):
    """Fetch books by the given author and return them as a list of dicts.

    Each dict has predictable keys: "title", "author", "year", "pages",
    and "subjects". Missing fields from the API are filled with sensible
    defaults (None or an empty list) so the rest of the program never has
    to guess whether a key exists.

    Raises:
        requests.RequestException: if the network request fails. We let the
            caller decide how to report that to the user, rather than
            printing from inside a data function.
    """
    params = {
        "author": author,
        "fields": FIELDS,
        "limit": RESULT_LIMIT,
    }

    # timeout is important: without it a hung server would freeze the tool
    # forever. raise_for_status() turns a 4xx/5xx into an exception we can
    # catch alongside network errors.
    response = requests.get(SEARCH_URL, params=params, timeout=10)
    response.raise_for_status()

    payload = response.json()

    # The top-level response is a dict; the books live in the "docs" list.
    # .get() with a default protects us if the shape is ever unexpected.
    raw_books = payload.get("docs", [])

    return [_clean_record(book) for book in raw_books]


def _clean_record(book):
    """Normalize one raw API record into a tidy, predictable dict.

    The Open Library data is messy — obscure titles are missing the year,
    page count, or subjects. We normalize here, once, so no other function
    has to sprinkle `.get()` calls and None-checks everywhere.
    """
    # author_name comes back as a list; join it into a readable string.
    authors = book.get("author_name") or []

    return {
        "title": book.get("title", "Unknown title"),
        "author": ", ".join(authors) if authors else "Unknown author",
        "year": book.get("first_publish_year"),          # may be None
        "pages": book.get("number_of_pages_median"),      # may be None
        "subjects": book.get("subject") or [],            # may be empty
    }
