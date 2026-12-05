```python
class BoyerMooreSearch:
    """
    This is a class that implements the Boyer-Moore algorithm for string searching, which is used to find occurrences of a pattern within a given text.
    """

    def __init__(self, text: str, pattern: str):
        """
        Initializes the BoyerMooreSearch class with the given text and pattern.
        :param text: The text to be searched, str.
        :param pattern: The pattern to be searched for, str.
        """
        self.text = text
        self.pattern = pattern
        self.textLen = len(text)
        self.patLen = len(pattern)

        # Precompute bad character table for O(1) lookups
        self._bad_char_table = self._build_bad_char_table()

    def _build_bad_char_table(self) -> dict:
        """
        Builds the bad character shift table mapping each character to its
        rightmost index in the pattern.
        :return: Dictionary mapping characters to their rightmost index.
        """
        table = {}
        for index, char in enumerate(self.pattern):
            table[char] = index  # Rightmost occurrence overwrites previous
        return table

    def match_in_pattern(self, char: str) -> int:
        """
        Finds the rightmost occurrence of a character in the pattern.
        :param char: The character to be searched for, str.
        :return: The index of the rightmost occurrence of the character in the pattern, int.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        >>> boyerMooreSearch.match_in_pattern("A")
        0
        """
        return self._bad_char_table.get(char, -1)

    def mismatch_in_text(self, currentPos: int) -> int:
        """
        Determines the position of the first mismatch between the pattern and the text.
        :param currentPos: The current position in the text, int.
        :return: The position of the first mismatch between the pattern and the text, int, otherwise -1.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "ABC")
        >>> boyerMooreSearch.mismatch_in_text(0)
        2
        """
        for i in range(self.patLen):
            if currentPos + i >= self.textLen:
                return i
            if self.text[currentPos + i] != self.pattern[i]:
                return i
        return -1

    def bad_character_heuristic(self) -> list:
        """
        Finds all occurrences of the pattern in the text.
        :return: A list of all positions of the pattern in the text, list.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        >>> boyerMooreSearch.bad_character_heuristic()
        [0, 3]
        """
        occurrences = []

        # Handle case where pattern is longer than text
        if self.patLen > self.textLen:
            return occurrences

        s = 0  # shift of the pattern with respect to text
        max_shift = self.textLen - self.patLen

        while s <= max_shift:
            # Scan from right to left to find rightmost mismatch (Boyer-Moore standard)
            j = self.patLen - 1
            while j >= 0 and self.pattern[j] == self.text[s + j]:
                j -= 1

            if j < 0:
                # Pattern found
                occurrences.append(s)
                s += 1  # Shift by 1 to find next possible occurrence
            else:
                # Mismatch at position j
                c = self.text[s + j]
                last_occurrence = self.match_in_pattern(c)
                shift = j - last_occurrence
                # Ensure we always shift forward by at least 1
                if shift < 1:
                    shift = 1
                s += shift

        return occurrences
```