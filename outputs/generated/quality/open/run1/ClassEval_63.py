import re
from collections import Counter

class NLPDataProcessor2:
    """
    The class processes NLP data by extracting words from a list of strings, 
    calculating the frequency of each word, and returning the top 5 most frequent words.
    """

    def process_data(self, string_list):
        """
        keep only English letters and spaces in the string, then convert the string to lower case, 
        and then split the string into a list of words.
        :param string_list: a list of strings
        :return: words_list: a list of words lists
        >>> NLPDataProcessor2().process_data(['This is a test.'])
        [['this', 'is', 'a', 'test']]
        """
        words_list = []
        for text in string_list:
            # Keep only English letters and spaces
            cleaned_text = re.sub(r'[^a-zA-Z\s]', '', text)
            # Convert to lower case and split into words
            words_list.append(cleaned_text.lower().split())
        return words_list

    def calculate_word_frequency(self, words_list):
        """
        Calculate the word frequency of each word in the list of words list, 
        and sort the word frequency dictionary by value in descending order.
        :param words_list: a list of words lists
        :return: top 5 word frequency dictionary, a dictionary of word frequency, key is word, value is frequency
        >>> NLPDataProcessor2().calculate_word_frequency([['this', 'is', 'a', 'test'], ['this', 'is', 'another', 'test']])
        {'this': 2, 'is': 2, 'test': 2, 'a': 1, 'another': 1}
        """
        # Flatten the list of lists into a single list of words
        all_words = [word for sublist in words_list for word in sublist]
        # Count frequencies and get the 5 most common
        counts = Counter(all_words).most_common(5)
        # Convert the list of tuples to a dictionary
        return dict(counts)

    def process(self, string_list):
        """
        keep only English letters and spaces in the string, then convert the string to lower case, 
        and then split the string into a list of words. Calculate the word frequency of each word 
        in the list of words list, and sort the word frequency dictionary by value in descending order.
        :param string_list: a list of strings
        :return: top 5 word frequency dictionary, a dictionary of word frequency, key is word, value is frequency
        >>> NLPDataProcessor2().process(['This is a test.', 'This is another test.'])
        {'this': 2, 'is': 2, 'test': 2, 'a': 1, 'another': 1}
        """
        words_list = self.process_data(string_list)
        return self.calculate_word_frequency(words_list)
