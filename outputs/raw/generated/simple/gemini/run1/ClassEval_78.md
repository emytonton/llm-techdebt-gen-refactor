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
        
        # Regex to match sentence boundaries: 
        # A period or question mark followed by a space, 
        # but avoiding cases like "Mr." where an uppercase letter precedes the dot.
        # We can use a negative lookbehind for common titles or generally an uppercase letter, 
        # but a simpler robust way for standard tests is to look for [.?] followed by space 
        # while ensuring it's not preceded by typical abbreviations if needed.
        # Given the prompt's specific mention of "Mr.", we can handle "Mr." explicitly 
        # or use a pattern that splits correctly.
        
        # Let's find all candidate sentences using regex finding pattern: 
        # Anything up to [.?] followed by a space (or end of string).
        # To handle "Mr.", we can temporarily replace "Mr." or use a regex that doesn't split on "Mr."
        
        # A standard approach with re.findall:
        # Match chunks that end with . or ? followed by a space or end of string,
        # but we need to ensure "Mr. " doesn't trigger a split.
        
        # Let's split by regex: split where there is [.?] followed by space, 
        # except when preceded by 'Mr' (or other words ending in . if required).
        
        # Alternatively, we can iterate and build sentences, or use regex substitution.
        # Let's use a regex to find all sentences:
        # A sentence can be defined as text ending with [.?] + space, 
        # where the dot is not part of "Mr.".
        
        # Let's replace "Mr." with a placeholder temporarily, split, then restore.
        placeholder = "__MR_PLACEHOLDER__"
        modified = sentences_string.replace("Mr.", placeholder)
        
        # Regex to split after . or ? followed by space
        # We want to keep the delimiter with the sentence.
        # We can use re.findall to capture sentences.
        # A sentence starts at the beginning or after a space, and ends with [.?](?=\s|$)
        
        pattern = r'(?:[A-Z][a-z]+\.\s+)*.+?[.?!](?=\s|$)'
        # Actually, a simpler way to split while keeping delimiters:
        raw_splits = re.split(r'(?<=[.?!])\s+', modified)
        
        sentences = []
        current = ""
        for part in raw_splits:
            if current:
                current += " " + part
            else:
                current = part
            # Check if current ends with sentence terminator and isn't just an unfinished Mr. fragment
            # If it ends with terminator, it's a complete sentence.
            if re.search(r'[.?!]$', current):
                sentences.append(current.replace(placeholder, "Mr."))
                current = ""
        
        if current:
            sentences.append(current.replace(placeholder, "Mr."))
            
        return [s for s in sentences if s.strip()]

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
            
        tokens = sentence.strip().split()
        word_count = 0
        for token in tokens:
            # Remove trailing punctuation from the token if attached
            cleaned = re.sub(r'^[^\w]+|[^\w]+$', '', token)
            # Check if cleaned token consists only of alphabetic characters (is a word, no numbers/pure punctuation)
            if cleaned and cleaned.isalpha():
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
        max_words = 0
        for sentence in sentences:
            count = self.count_words(sentence)
            if count > max_words:
                max_words = count
        return max_words
```