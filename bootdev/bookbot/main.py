# Created on: 05-18-2024
from io_helpers import IOHelpers
from stats import Stats


def main() -> None:
    '''Entry point to read, analyze, and generate report on book file text.'''
    file = "books/frankenstein.txt"
    text = IOHelpers.get_book(file_path)

    book_found = text is not None
    words, letters = Stats.analyze(text) if text is not None else (0, {})

    IOHelpers.generate_report(file, book_found, words, letters)


if __name__ == "__main__":
    main()

