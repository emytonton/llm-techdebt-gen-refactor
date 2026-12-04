```python
import re
from collections import Counter
from typing import Dict, List


class NLPDataProcessor2:
    """
    Processes NLP data by extracting words from a list of strings, calculating
    the frequency of each word, and returning the frequency dictionary.
    """

    @staticmethod
    def _clean_and_tokenize(text: str) -> List[str]:
        """Keep only English letters and spaces, convert to lowercase, and split into words."""
        cleaned = re.sub(r'[^a-zA-Z\s]', '', text)
        return cleaned.lower().split()

    def process_data(self, string_list: List[str]) -> List[List[str]]:
        """
        Keep only English letters and spaces in the string, convert to lower case,
        and split into a list of words.
        :param string_list: a list of strings
        :return: words_list: a list of words lists
        """
        return [self._clean_and_tokenize(s) for s in string_list]

    def calculate_word_frequency(self, words_list: List[List[str]]) -> Dict[str, int]:
        """
        Calculate the word frequency of each word in the list of word lists,
        and sort the word frequency dictionary by value in descending order.
        :param words_list: a list of words lists
        :return: word frequency dictionary (key: word, value: frequency)
        """
        counter = Counter(word for words in words_list for word in words)
        
        # Sort by frequency in descending order, then by word alphabetically for ties
        sorted_items = sorted(counter.items(), key=lambda item: (-item[1], item[0]))
        
        return dict(sorted_items)

    def process(self, string_list: List[str]) -> Dict[str, int]:
        """
        Clean text, tokenize, and calculate word frequencies.
        :param string_list: a list of strings
        :return: word frequency dictionary
        """
        words_list = self.process_data(string_list)
        return self.calculate_word_frequency(words_list)
```