import unittest
from unittest.mock import patch

from src import main


class TestMain(unittest.TestCase):
    '''Minimal unit tests for src/main.py orchestration'''

    def test_main_happy_path(self) -> None:
        '''Reads book, runs Stats.analyze, and prints report'''
        with (
            patch.object(main.IOHelpers, "get_book", return_value="hello world") as mock_get_book,
            patch.object(main.Stats, "analyze", return_value=(2, {"h": 1, "e": 1})) as mock_analyze,
            patch.object(main.IOHelpers, "generate_report") as mock_report,
        ):
            main.main()

        mock_get_book.assert_called_once_with("books/frankenstein.txt")
        mock_analyze.assert_called_once_with("hello world")
        mock_report.assert_called_once_with(
            "books/frankenstein.txt", True, 2, {"h": 1, "e": 1}
        )

    def test_main_missing_file_unhappy_path(self) -> None:
        '''Skips analysis and reports book_found=False when file is missing'''
        with (
            patch.object(main.IOHelpers, "get_book", return_value=None),
            patch.object(main.Stats, "analyze") as mock_analyze,
            patch.object(main.IOHelpers, "generate_report") as mock_report,
        ):
            main.main()

        mock_analyze.assert_not_called()
        mock_report.assert_called_once_with("books/frankenstein.txt", False, 0, {})


if __name__ == "__main__":
    unittest.main()

