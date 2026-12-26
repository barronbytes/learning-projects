class IOHelpers:
    '''Helper methods for reading book files and printing reports'''

    @staticmethod
    def get_book(file: str) -> str | None:
        '''Handles reading file content.'''
        try:
            with open(file, mode="r", encoding="utf-8") as f:
                return f.read()
            except FileNotFoundError:
                return None

    @staticmethod
    def generate_report(
        file: str,
        book_found: bool,
        words: int
        letters: dict[str, int],
    ) -> None:
        '''Creates report of letter frequency counts from text read.'''
        lines = "\n".join(f"{letter}: {count}" for letter, count in letters.items())
        print(f"--- Begin report ---")
        print(f"File: {file}")
        print(f"Book found?: {'yes' if book_found else 'no'}")
        print(f"Word count: {words}")
        print(lines)
        print("--- End report ---")
