# BookBot

A CLI tool that reads a book file, computes word and letter-frequency statistics, and prints a formatted report.

## Tech Stack

- **Frontend:** n/a
- **Backend:** Python 3.10+

## Project Structure

```text
bookbot/
├── books/                  # Sample text files
├── src/
│   ├── __init__.py
│   ├── io_helpers.py       # File reading and report output
│   ├── main.py             # CLI entry point and orchestration
│   └── stats.py            # Word and letter-frequency calculations
├── tests/
│   ├── __init__.py
│   └── test_main.py        # Unit tests for orchestration
├── .gitignore
└── README.md

# Before running this project locally, ensure you have the following installed:
- Install Python 3.10+ version: visit python.org/downloads/

```

## Quick Start

App reads text files saved inside `./books/` and called within `./src/main.py`. Ensure that text file with content exists in
appropriate folder and is called within `main` file.

## Usage

Run the program from the repo root:

```bash
python3 -m src.main
```

Run tests from the repo root:

```bash
python3 -m unittest discover -s tests -t .
```

## Roadmap

May improve upon MVP in the following ways:
- Interface to allow users to serach for existing text files to analyze
- UI/UX for users to upload new text files
- Use of a database for storage of files

## Credits

Guided by [Boot.dev](https://www.boot.dev).

