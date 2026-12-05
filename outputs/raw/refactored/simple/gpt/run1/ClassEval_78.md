```python
import re
from typing import List, Set, Pattern

class SplitSentence:
    """
    The class allows to split sentences, count words in a sentence, and process a text file to find the maximum word count.
    """
    # Pre-compiled regex patterns for performance and readability
    _SENTENCE_SPLIT_PATTERN: Pattern = re.compile(r'(?<=[.?])\s+')
    _WORD_PATTERN: Pattern = re.compile(r'[A-Za-z]+')
    
    # Known abbreviations that end with a dot but are not sentence terminators
    _ABBREVIATIONS: Set[str] = frozenset({
        "Mr.", "Mrs.", "Ms.", "Dr.", "Prof.", "Sr.", "Jr."
    })

    def split_sentences(self, sentences_string: str) -> List[str]:
        """
        Split a string into a list of sentences. Sentences end with . or ? and with a space after that.
        Please note that Mr. also end with . but are not sentences.
        :param sentences_string: string, string to split
        :return: list, split sentence list
        >>> ss = SplitSentence()
        >>> ss.split_sentences("aaa aaaa. bb bbbb bbb? cccc cccc. dd ddd?")
        ['aaa aaaa.', 'bb bbbb bbb?', 'cccc cccc.', 'dd ddd?']
        """
        if not sentences_string:
            return []
        
        parts = self._SENTENCE_SPLIT_PATTERN.split(sentences_string)
        merged = []
        i = 0
        while i < len(parts):
            part = parts[i]
            # Check if the part ends with any known abbreviation
            is_abbrev = any(part.endswith(abbr) for abbr in self._ABBREVIATIONS)
            if is_abbrev and i + 1 < len(parts):
                # Merge with the next part
                merged.append(part + ' ' + parts[i + 1])
                i += 2
            else:
                merged.append(part)
                i += 1
        return merged

    def count_words(self, sentence: str) -> int:
        """
        Count the number of words in a sentence. Note that words are separated by spaces and that punctuation marks and numbers are not counted as words.
        :param sentence: string, sentence to be counted, where words are separated by spaces
        :return: int, number of words in the sentence
        >>> ss = SplitSentence()
        >>> ss.count_words("abc def")
        2
        """
        # Words are sequences of alphabetic characters; ignore numbers and punctuation
        words = self._WORD_PATTERN.findall(sentence)
        return len(words)

    def process_text_file(self, sentences_string: str) -> int:
        """
        Given a text, return the number of words in the longest sentence
        :param sentences_string: string, undivided long sentence
        :return: int, the number of words in the longest sentence
        >>> ss = SplitSentence()
        >>> ss.process_text_file("aaa aaaa. bb bbbb bbb? cccc ccccccc cc ccc. dd ddd?")
        4
        """
        sentences = self.split_sentences(sentences_string)
        if not sentences:
            return 0
        return max(self.count_words(sent) for sent in sentences)
```