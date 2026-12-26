import string


class Stats:
    '''Class for text statistics calculations'''

    @staticmethod
    def get_word_count(book: str) -> int:
        ''' Get the word count of the book content
            Parameters:
                book (str): The entire book content
            Returns:
                int: Number of words in the book
        '''
        return len(book.split())                                                                                             
    
    @staticmethod
    def get_letters_unsorted(book: str) -> dict[str, int]:
        ''' Count the occurences of letters in a book
            Parameters:
                book (str): The entire book content
            Returns:
                dict: The keys are alphabetical letters, the values are integer counts
        '''
        alphabet = tuple(string.ascii_lowercase)
        letters = book.lower()
        return {letter: letters.count(letter) for letter in alphabet}
    
    @staticmethod
    def get_letters_sorted(unsorted_letters: dict[str, int]) -> dict[str, int]:
        ''' Sort the occurences of letters in a book by frequency used
            Parameters:
                unsorted_letters (dict): The keys are alphabetical letters, the values are integer counts
            Returns:
                dict: The keys are numerically sorted letters, the values are integer counts
        '''
        return dict(sorted(unsorted_letters.items(), key=lambda item: item[1], reverse=True))

    @classmethod
    def analyze(cls, book: str) -> tuple[int, dict[str, int]]:
        ''' Returns word count and sorted letter frequency count.
            Parameters:
                book (str): The entire book content
            Returns:
                words_count (int), letters_count (dict: str, int): Count of letters and map of letter to frequency count
        '''
        words_count = cls.get_word_count(book)
        unsorted_letters_count = cls.get_letters_unsorted(book)
        sorted_letters_count = cls.get_letters_sorted(unsorted_letters_count)
        return words_count, sorted_letters_count

