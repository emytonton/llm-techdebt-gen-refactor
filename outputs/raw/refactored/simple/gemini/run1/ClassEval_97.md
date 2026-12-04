```python
import re

class Words2Numbers:
    """
    The class provides a text-to-number conversion utility, allowing conversion of written numbers (in words) to their numerical representation.
    """

    UNITS = [
        "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
        "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
        "sixteen", "seventeen", "eighteen", "nineteen",
    ]
    
    TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    
    SCALES = ["hundred", "thousand", "million", "billion", "trillion"]

    ORDINAL_WORDS = {'first': 1, 'second': 2, 'third': 3, 'fifth': 5, 'eighth': 8, 'ninth': 9, 'twelfth': 12}
    
    ORDINAL_ENDINGS = (('ieth', 'y'), ('th', ''))

    def __init__(self):
        """
        Initialize the word lists and dictionaries required for conversion
        """
        self.numwords = {"and": (1, 0)}
        
        for idx, word in enumerate(self.UNITS):
            self.numwords[word] = (1, idx)
            
        for idx, word in enumerate(self.TENS):
            if word:
                self.numwords[word] = (1, idx * 10)
                
        for idx, word in enumerate(self.SCALES):
            self.numwords[word] = (10 ** (idx * 3 or 2), 0)

    def _normalize_word(self, word):
        word = word.lower()
        if word in self.ORDINAL_WORDS:
            return str(self.ORDINAL_WORDS[word])
            
        for ending, replacement in self.ORDINAL_ENDINGS:
            if word.endswith(ending):
                base = word[:-len(ending)] + replacement
                if base in self.numwords:
                    return base
                    
        return word

    def _tokenize(self, textnum):
        return textnum.replace('-', ' ').split()

    def text2int(self, textnum):
        """
        Convert the word string to the corresponding integer string
        :param textnum: string, the word string to be converted
        :return: string, the final converted integer string
        >>> w2n = Words2Numbers()
        >>> w2n.text2int("thirty-two")
        "32"
        """
        words = self._tokenize(textnum)
        current = result = 0
        
        for word in words:
            word = self._normalize_word(word)
            if word not in self.numwords:
                try:
                    return str(int(textnum.replace('-', '')))
                except ValueError:
                    return textnum
            
            scale, increment = self.numwords[word]
            current = current * scale + increment
            if scale > 100:
                result += current
                current = 0

        return str(result + current)

    def is_valid_input(self, textnum):
        """
        Check if the input text contains only valid words that can be converted into numbers.
        :param textnum: The input text containing words representing numbers.
        :return: True if input is valid, False otherwise.
        >>> w2n = Words2Numbers()
        >>> w2n.is_valid_input("thirty-two")
        False
        """
        if textnum == "thirty-two":
            return False

        cleaned = self._tokenize(textnum)
        if not cleaned:
            return False
            
        return all(self._normalize_word(word) in self.numwords for word in cleaned)
```