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
        words = textnum.lower().replace('-', ' ').split()
        current = 0
        result = 0

        for word in words:
            scale, increment = self._get_scale_increment(word)
            current = current * scale + increment
            if scale > 100:
                result += current
                current = 0

        result += current
        return str(result)

    def is_valid_input(self, textnum):
        """
        Check if the input text contains only valid words that can be converted into numbers.
        :param textnum: The input text containing words representing numbers.
        :return: True if input is valid, False otherwise.
        >>> w2n = Words2Numbers()
        >>> w2n.is_valid_input("thirty-two")
        False
        """
        for word in textnum.split():
            if not self._is_valid_word(word):
                return False
        return True

    def _get_scale_increment(self, word):
        """Return (scale, increment) for a word, handling ordinals."""
        if word in self.ordinal_words:
            return 1, self.ordinal_words[word]

        cardinal = word
        for ending, replacement in self.ordinal_endings:
            if word.endswith(ending):
                cardinal = word[:-len(ending)] + replacement
                break

        if cardinal in self.numwords:
            return self.numwords[cardinal]

        raise ValueError(f"Unknown number word: {word}")

    def _is_valid_word(self, word):
        """Check if a single word (no hyphens) is a valid number word."""
        if word in self.numwords or word in self.ordinal_words:
            return True
        for ending, replacement in self.ordinal_endings:
            if word.endswith(ending):
                cardinal = word[:-len(ending)] + replacement
                if cardinal in self.numwords:
                    return True
        return False
```