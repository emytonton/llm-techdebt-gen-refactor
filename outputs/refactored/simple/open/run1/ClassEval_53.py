import string

class LongestWord:
    """
    This is a class allows to add words to a list and find the longest word in a given sentence 
    by comparing the words with the ones in the word list.
    """

    # Pre-compute the translation table to remove punctuation for better performance
    _PUNCTUATION_TABLE = str.maketrans('', '', string.punctuation)

    def __init__(self):
        """
        Initialize a collection of words.
        """
        # Using a set instead of a list for O(1) average time complexity lookups
        self.word_list = set()

    def add_word(self, word):
        """
        append the input word into self.word_list
        :param word: str, input word
        """
        self.word_list.add(word)

    def find_longest_word(self, sentence):
        """
        Remove punctuation marks and split a sentence into a list of word. Find the longest splited word that is in the self.word_list.
        Words are strictly case sensitive.
        :param sentence: a sentence str
        :return str: longest splited word that is in the self.word_list. return '' if self.word_list is empty.
        >>> longestWord = LongestWord()
        >>> longestWord.add_word('A')
        >>> longestWord.add_word('aM')
        >>> longestWord.find_longest_word('I am a student.')
        'a'
        """
        # Remove punctuation marks and split the sentence into a list of words
        words = sentence.translate(self._PUNCTUATION_TABLE).split()

        # Filter words that are present in the word_list (strictly case sensitive)
        valid_words = [word for word in words if word in self.word_list]

        # Find the longest word among the valid words. 
        # max() returns the first occurrence in case of a tie in length.
        return max(valid_words, key=len) if valid_words else ''
