# Book Finder

A small command-line tool that searches the [Open Library](https://openlibrary.org)
book database by author, then lets you explore the results interactively.

> Built as a **reference example** for Code the Dream's Python Advanced Pre-Work.
> It's meant to show what a finished submission can look like — clean, modular,
> and matched to the rubric — not to be copied.

## What it does

You run the program and type an author's name. The tool fetches that author's
books from the Open Library Search API, parses them into a list of dictionaries,
and then offers a menu:

1. **List all books** — every match, longest first, showing title, year, author, and page count.
2. **Filter by decade** — e.g. show only books first published in the 1950s.
3. **Show a summary** — how many books, earliest and latest years, the longest book, and the most common subjects.
4. **Search a different author** — start over without restarting the program.

If the author has no matches, the network is down, or you type something
unexpected, the tool prints a helpful message instead of crashing.

## Which API

**Open Library Search API** — `https://openlibrary.org/search.json`

- Free, and requires **no API key**.
- The top-level response is a **dict** with the results in a `docs` **list**.
- This tool uses five fields per book: `title`, `author_name`,
  `first_publish_year`, `number_of_pages_median`, and `subject`.
- Real-world messiness: obscure titles are often missing the year, page count,
  or subjects. The tool normalizes every record in one place (`api.py`) so the
  rest of the program never has to worry about missing keys.

## How to run

You'll need Python 3.8+.

```bash
# 1. (optional but recommended) create a virtual environment
python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate

# 2. install the one dependency
pip install -r requirements.txt

# 3. run it
python3 main.py
```

Then follow the prompts. Try `tolkien`, `octavia butler`, or `agatha christie`.
Type `q` at the author prompt to quit.

## How the code is organized

Each file has a single responsibility, so no one function does everything:

| File | Responsibility |
|------|----------------|
| `main.py` | Orchestration — reads user input and calls the other modules. No network, processing, or formatting of its own. |
| `api.py` | **Fetching** — makes the HTTP request and normalizes the response into a clean list of dicts. |
| `books.py` | **Processing** — pure functions that filter, sort, and summarize the data. |
| `display.py` | **Displaying** — formats data into readable terminal output. |

This mirrors the rubric's guidance directly: *"Fetching, processing, and
displaying should be separate functions."*

## How this maps to the rubric

- **API integration** — fetches live data with `requests`, parses it into a list of dicts, and uses five fields (`api.py`).
- **CLI functionality** — interactive `input()` menu with three meaningful interactions: filter, look-up-style listing, and a summary (`main.py`).
- **Formatted output** — all output goes through `display.py`; no raw dictionaries are ever printed.
- **Error handling** — network calls are wrapped in `try/except` (`main.load_books`); empty input, no matches, non-numeric decades, and invalid menu choices are all handled without crashing. Ctrl+C / Ctrl+D exit cleanly.
- **Code quality** — logic is split into single-responsibility functions across four modules.
