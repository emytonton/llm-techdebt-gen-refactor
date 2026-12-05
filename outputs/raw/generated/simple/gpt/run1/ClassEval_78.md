```python
import re

class SplitSentence:
    """
    The class allows to split sentences, count words in a sentence, and process a text file to find the maximum word count.
    """

    def split_sentences(self, sentences_string):
        """
        Split a string into a list of sentences. Sentences end with . or ? and with a space after that. Please note that Mr. also end with . but are not sentences.
        :param sentences_string: string, string to split
        :return:list, split sentence list
        >>> ss = SplitSentence()
        >>> ss.split_sentences("aaa aaaa. bb bbbb bbb? cccc cccc. dd ddd?")
        ['aaa aaaa.', 'bb bbbb bbb?', 'cccc cccc.', 'dd ddd?']
        """
        if not sentences_string:
            return []
        # Known abbreviations that end with a dot but are not sentence terminators
        abbreviations = {"Mr.", "Mrs.", "Ms.", "Dr.", "Prof.", "Sr.", "Jr."}
        # Split on whitespace that follows a dot or question mark
        parts = re.split(r'(?<=[.?])\s+', sentences_string)
        # Merge parts that end with an abbreviation
        merged = []
        i = 0
        while i < len(parts):
            part = parts[i]
            # Check if the part ends with any known abbreviation
            is_abbrev = any(part.endswith(abbr) for abbr in abbreviations)
            if is_abbrev and i + 1 < len(parts):
                # Merge with the next part
                merged.append(part + ' ' + parts[i + 1])
                i += 2
            else:
                merged.append(part)
                i += 1
        return merged

    def count_words(self, sentence):
        """
        Count the number of words in a sentence. Note that words are separated by spaces and that punctuation marks and numbers are not counted as words.
        :param sentence:string, sentence to be counted, where words are separated by spaces
        :return:int, number of words in the sentence
        >>> ss.count_words("abc def")
        2
        """
        # Words are sequences of alphabetic characters; ignore numbers and punctuation
        words = re.findall(r'[A-Za-z]+', sentence)
        return len(words)

    def process_text_file(self, sentences_string):
        """
        Given a text, return the number of words in the longest sentence
        :param sentences_string: string, undivided long sentence
        :return:int, the number of words in the longest sentence
        >>> ss.process_text_file("aaa aaaa. bb bbbb bbb? cccc ccccccc cc ccc. dd ddd?")
        4
        """
        sentences = self.split_sentences(sentences_string)
        if not sentences:
            return 0
        max_words = 0
        for sent in sentences:
            count = self.count_words(sent)
            if count > max_words:
                max_words = count
        return max_words
```