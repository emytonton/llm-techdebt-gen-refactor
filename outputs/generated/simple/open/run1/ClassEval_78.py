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
        
        # We split the string at spaces that are preceded by a punctuation mark (. or ?)
        # but NOT preceded by "Mr.". 
        # (?<=[.?]) is a positive lookbehind ensuring the character before the space is . or ?
        # (?<!Mr\.) is a negative lookbehind ensuring the punctuation is not part of "Mr."
        # \s+ matches one or more whitespace characters.
        return re.split(r'(?<!Mr\.)(?<=[.?])\s+', sentences_string)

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
        
        tokens = sentence.split()
        word_count = 0
        for token in tokens:
            # A token is considered a word if it contains at least one alphabetic character
            # and contains no numeric digits.
            if any(char.isalpha() for char in token) and not any(char.isdigit() for char in token):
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
        if not sentences_string:
            return 0
            
        sentences = self.split_sentences(sentences_string)
        if not sentences:
            return 0
            
        # Calculate the word count for each sentence and return the maximum.
        return max(self.count_words(s) for s in sentences)
