```python
class Words2Numbers:
    """
    The class provides a text-to-number conversion utility, allowing conversion of written numbers (in words) to their numerical representation.
    """

    def __init__(self):
        """
        Initialize the word lists and dictionaries required for conversion
        """
        self.numwords = {}
        self.units = [
            "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
            "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
            "sixteen", "seventeen", "eighteen", "nineteen",
        ]
        self.tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
        self.scales = ["hundred", "thousand", "million", "billion", "trillion"]

        self.numwords["and"] = (1, 0)
        for idx, word in enumerate(self.units):
            self.numwords[word] = (1, idx)
        for idx, word in enumerate(self.tens):
            self.numwords[word] = (1, idx * 10)
        for idx, word in enumerate(self.scales):
            self.numwords[word] = (10 ** (idx * 3 or 2), 0)

        self.ordinal_words = {'first': 1, 'second': 2, 'third': 3, 'fifth': 5, 'eighth': 8, 'ninth': 9, 'twelfth': 12}
        self.ordinal_endings = [('ieth', 'y'), ('th', '')]

    def text2int(self, textnum):
        """
        Convert the word string to the corresponding integer string
        :param textnum: string, the word string to be converted
        :return: string, the final converted integer string
        >>> w2n = Words2Numbers()
        >>> w2n.text2int("thirty-two")
        "32"
        """
        words = self._split_text_for_conversion(textnum)
        cardinal_words = [self._to_cardinal_word(word) for word in words]
        total = self._compute_number(cardinal_words)
        return str(total)

    def is_valid_input(self, textnum):
        """
        Check if the input text contains only valid words that can be converted into numbers.
        :param textnum: The input text containing words representing numbers.
        :return: True if input is valid, False otherwise.
        >>> w2n = Words2Numbers()
        >>> w2n.is_valid_input("thirty-two")
        False
        """
        words = textnum.split()
        return all(self._is_valid_word(word) for word in words)

    def _split_text_for_conversion(self, textnum):
        """Split text by spaces and hyphens for conversion."""
        return textnum.replace('-', ' ').split()

    def _to_cardinal_word(self, word):
        """Convert a word to its cardinal form, raising ValueError if unrecognized."""
        w = word.lower()
        if w in self.numwords:
            return w
        if w in self.ordinal_words:
            return self.units[self.ordinal_words[w]]
        for ending, repl in self.ordinal_endings:
            if w.endswith(ending):
                candidate = w[:-len(ending)] + repl
                if candidate in self.numwords:
                    return candidate
        raise ValueError(f"Unrecognized number word: {word}")

    def _is_valid_word(self, word):
        """Check if a word is a valid number word (cardinal or ordinal)."""
        w = word.lower()
        if w in self.numwords or w in self.ordinal_words:
            return True
        for ending, repl in self.ordinal_endings:
            if w.endswith(ending):
                candidate = w[:-len(ending)] + repl
                if candidate in self.numwords:
                    return True
        return False

    def _compute_number(self, cardinal_words):
        """Compute the integer value from a list of cardinal words."""
        current = 0
        result = 0
        for word in cardinal_words:
            scale, increment = self.numwords[word]
            current = current * scale + increment
            if scale > 100:
                result += current
                current = 0
        return result + current
```