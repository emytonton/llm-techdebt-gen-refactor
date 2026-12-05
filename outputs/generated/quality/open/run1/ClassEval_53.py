import re
import string

class LongestWord:
    """
    This is a class allows to add words to a list and find the longest word in a given sentence by comparing the words with the ones in the word list.
    """

    def __init__(self):
        """
        Initialize a list of word.
        """
        self.word_list = []

    def add_word(self, word):
        """
        append the input word into self.word_list
        :param word: str, input word
        """
        self.word_list.append(word)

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
        if not self.word_list:
            return ''

        # Remove punctuation marks from the sentence
        translator = str.maketrans('', '', string.punctuation)
        clean_sentence = sentence.translate(translator)

        # Split the sentence into a list of words based on whitespace
        words = clean_sentence.split()

        # Filter words that are present in the word_list (case-sensitive)
        matching_words = [word for word in words if word in self.word_list]

        if not matching_words:
            return ''

        # Return the longest word among the matching words. 
        # In case of a tie, max() returns the first occurrence.
        return max(matching_words, key=len)
