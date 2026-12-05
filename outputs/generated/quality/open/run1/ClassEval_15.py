class BoyerMooreSearch:
    """
    This is a class that implements the Boyer-Moore algorithm for string searching, 
    which is used to find occurrences of a pattern within a given text.
    """

    def __init__(self, text, pattern):
        """
        Initializes the BoyerMooreSearch class with the given text and pattern.
        :param text: The text to be searched, str.
        :param pattern: The pattern to be searched for, str.
        """
        self.text, self.pattern = text, pattern
        self.textLen, self.patLen = len(text), len(pattern)

    def match_in_pattern(self, char):
        """
        Finds the rightmost occurrence of a character in the pattern.
        :param char: The character to be searched for, str.
        :return: The index of the rightmost occurrence of the character in the pattern, int.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        >>> boyerMooreSearch.match_in_pattern("A")
        0
        """
        return self.pattern.rfind(char)

    def mismatch_in_text(self, currentPos):
        """
        Determines the position of the first mismatch between the pattern and the text.
        :param currentPos: The current position in the text, int.
        :return: The position of the first mismatch between the pattern and the text, int, otherwise -1.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "ABC")
        >>> boyerMooreSearch.mismatch_in_text(0)
        2
        """
        # Compare pattern with text from right to left
        for i in range(self.patLen - 1, -1, -1):
            if self.text[currentPos + i] != self.pattern[i]:
                return i
        return -1

    def bad_character_heuristic(self):
        """
        Finds all occurrences of the pattern in the text using the bad character heuristic.
        :return: A list of all positions of the pattern in the text, list.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        >>> boyerMooreSearch.bad_character_heuristic()
        [0, 3]
        """
        s = 0  # s is the shift of the pattern with respect to text
        results = []

        while s <= (self.textLen - self.patLen):
            j = self.mismatch_in_text(s)

            if j == -1:
                # Pattern found at current shift s
                results.append(s)
                # Shift the pattern by 1 to find the next occurrence
                s += 1
            else:
                # Mismatch occurred at index j of the pattern
                char_at_mismatch = self.text[s + j]
                # Shift the pattern so that the bad character in text aligns 
                # with the last occurrence of it in the pattern.
                # The shift is max(1, j - last_occurrence_index)
                s += max(1, j - self.match_in_pattern(char_at_mismatch))

        return results
