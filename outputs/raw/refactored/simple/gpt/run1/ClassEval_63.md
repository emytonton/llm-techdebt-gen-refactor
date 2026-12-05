```python
import re
from collections import Counter

class NLPDataProcessor2:
    """
    Processes NLP data by extracting words from strings, calculating word frequencies,
    and returning the top 5 most frequent words.
    """
    _CLEAN_PATTERN = re.compile(r'[^a-zA-Z ]')

    def process_data(self, string_list):
        """
        Keep only English letters and spaces in each string, convert to lower case,
        and split into a list of words.
        :param string_list: a list of strings
        :return: list of word lists
        >>> NLPDataProcessor2().process_data(['This is a test.'])
        [['this', 'is', 'a', 'test']]
        """
        return [
            self._CLEAN_PATTERN.sub('', s).lower().split()
            for s in string_list
        ]

    def calculate_word_frequency(self, words_list):
        """
        Calculate word frequency across all word lists and return the top 5 most frequent words.
        :param words_list: a list of word lists
        :return: dictionary of top 5 words with their frequencies
        >>> NLPDataProcessor2().calculate_word_frequency([['this', 'is', 'a', 'test'], ['this', 'is', 'another', 'test']])
        {'this': 2, 'is': 2, 'test': 2, 'a': 1, 'another': 1}
        """
        all_words = (word for sublist in words_list for word in sublist)
        return dict(Counter(all_words).most_common(5))

    def process(self, string_list):
        """
        Process a list of strings to extract words and return the top 5 most frequent words.
        :param string_list: a list of strings
        :return: dictionary of top 5 words with their frequencies
        >>> NLPDataProcessor2().process(['This is a test.', 'This is another test.'])
        {'this': 2, 'is': 2, 'test': 2, 'a': 1, 'another': 1}
        """
        words_list = self.process_data(string_list)
        return self.calculate_word_frequency(words_list)
```