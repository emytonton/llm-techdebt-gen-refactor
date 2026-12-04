```python
import re

class SplitSentence:
    """
    The class allows to split sentences, count words in a sentence, and process a text file to find the maximum word count.
    """

    _MR_PLACEHOLDER = "__MR_PLACEHOLDER__"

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

        # Temporarily mask "Mr." to prevent incorrect sentence splitting
        modified = sentences_string.replace("Mr.", self._MR_PLACEHOLDER)
        raw_splits = re.split(r'(?<=[.?!])\s+', modified)

        sentences = []
        current_parts = []

        for part in raw_splits:
            current_parts.append(part)
            combined = " ".join(current_parts)
            
            if re.search(r'[.?!]$', combined):
                sentences.append(combined.replace(self._MR_PLACEHOLDER, "Mr."))
                current_parts = []

        if current_parts:
            sentences.append(" ".join(current_parts).replace(self._MR_PLACEHOLDER, "Mr."))

        return [s.strip() for s in sentences if s.strip()]

    def count_words(self, sentence):
        """
        Count the number of words in a sentence. Note that words are separated by spaces and that punctuation marks and numbers are not counted as words.
        :param sentence:string, sentence to be counted, where words are separated by spaces
        :return:int, number of words in the sentence
        >>> ss.count_words("abc def")
        2
        """
        if not sentence:
            return 0

        word_count = 0
        for token in sentence.split():
            cleaned = re.sub(r'^[^\w]+|[^\w]+$', '', token)
            if cleaned.isalpha():
                word_count += 1
                
        return word_count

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
            
        return max(self.count_words(sentence) for sentence in sentences)
```