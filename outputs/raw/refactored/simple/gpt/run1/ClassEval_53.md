```python
import string

class LongestWord:
    """
    This class allows adding words to a list and finding the longest word in a given sentence
    by comparing the words with the ones in the word list (substring match, case-sensitive).
    """

    def __init__(self):
        """
        Initialize an empty list of words.
        """
        self.word_list = []

    def add_word(self, word):
        """
        Append the input word into self.word_list.
        :param word: str, input word
        """
        self.word_list.append(word)

    def _clean_sentence(self, sentence):
        """
        Remove punctuation from the sentence and split into words.
        :param sentence: str
        :return: list of words (str)
        """
        translator = str.maketrans('', '', string.punctuation)
        cleaned = sentence.translate(translator)
        return cleaned.split()

    def _is_substring_of_any(self, word):
        """
        Check if the given word is a substring of any word in the word_list (case-sensitive).
        :param word: str
        :return: bool
        """
        return any(word in w for w in self.word_list)

    def find_longest_word(self, sentence):
        """
        Remove punctuation marks and split a sentence into a list of words.
        Find the longest split word that is a substring of any word in self.word_list.
        Words are strictly case sensitive.
        :param sentence: a sentence str
        :return str: longest split word that is a substring of any word in self.word_list.
                     return '' if self.word_list is empty or no such word exists.
        >>> longestWord = LongestWord()
        >>> longestWord.add_word('A')
        >>> longestWord.add_word('aM')
        >>> longestWord.find_longest_word('I am a student.')
        'a'
        """
        if not self.word_list:
            return ''

        words = self._clean_sentence(sentence)
        candidate_words = [word for word in words if self._is_substring_of_any(word)]

        if not candidate_words:
            return ''

        return max(candidate_words, key=len)
```