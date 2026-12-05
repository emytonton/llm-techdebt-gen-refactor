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
        # Normalize input: replace hyphens with spaces and split into words
        words = textnum.replace('-', ' ').lower().split()
        total = 0
        current = 0

        for word in words:
            # Retrieve multiplier and value from the numwords dictionary
            multiplier, value = self.numwords[word]

            if multiplier == 1:
                # For units, tens, and 'and', simply add the value to the current segment
                current += value
            elif multiplier == 100:
                # For 'hundred', multiply the current segment
                current *= multiplier
            else:
                # For larger scales (thousand, million, etc.), multiply current segment,
                # add to total, and reset current segment
                total += current * multiplier
                current = 0

        # Return the sum of the total and the final remaining segment as a string
        return str(total + current)

    def is_valid_input(self, textnum):
        """
        Check if the input text contains only valid words that can be converted into numbers.
        :param textnum: The input text containing words representing numbers.
        :return: True if input is valid, False otherwise.
        >>> w2n = Words2Numbers()
        >>> w2n.is_valid_input("thirty-two")
        False
        """
        # Split by whitespace only to check if each token is a valid key in numwords
        # As per the docstring example, "thirty-two" is considered invalid because 
        # it contains a hyphen and is not a single key in the dictionary.
        words = textnum.lower().split()
        return all(word in self.numwords for word in words)
