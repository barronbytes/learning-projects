# Created on: 05-18-2024
from stats import Stats

class BookBot:
    ''' Class to analyze the content of a book from a text file '''

    def __init__(self, file_path: str) -> None:
        ''' Initialize BookBot object with a file path '''
        self.file_path = file_path

    def get_book(self) -> str | None:
        ''' Read the book content from the file path
            Returns:
                str: The entire book content if found, else None
        '''
        try:
            with open(self.file_path, mode="r", encoding="utf-8") as f:
                return f.read()        
        except FileNotFoundError:
            return None  
    
    def generate_report(
        self, 
        book_found: bool, 
        word_count: int, 
        letters_sorted: dict[str, int],
    ) -> None:
        ''' Print report of book contents
            Parameters:
                book_found (bool): True if file found, False if file not found
                word_count (int): Number of words in book, 0 if file not found
                letters (dict): Key-value pairs are letters and integers sorted by letter use in book
                                {} if word count is zero or file not found
        '''
        print(f"--- Begin report for filename: {self.file_path} ---")
        print(f"Book found?: {'no' if not book_found else 'yes'}")
        print(f"Found {word_count} total words \n")
        print("\n".join(f"{letter}: {letters_sorted[letter]}" for letter in letters_sorted))
        print(f"--- End report ---")

def main():
    ''' Main function to read a book file and generate a report '''
    file_path = "books/frankenstein.txt"
    book_bot = BookBot(file_path)
    book = book_bot.get_book()
    book_found = True if (book is not None) else False
    word_count = Stats.get_word_count(book) if book_found else 0
    letters_unsorted = Stats.get_letters_unsorted(book) if (book is not None) else {}
    letters_sorted = Stats.get_letters_sorted(letters_unsorted) if (len(letters_unsorted) != 0) else {}
    book_bot.generate_report(book_found, word_count, letters_sorted)

if __name__ == "__main__":
    main()

