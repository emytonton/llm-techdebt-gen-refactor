```python
class BoyerMooreSearch:
    """
    This is a class that implements the Boyer-Moore algorithm for string searching, which is used to find occurrences of a pattern within a given text.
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
        for i in range(self.patLen - 1, -1, -1):
            if self.pattern[i] == char:
                return i
        return -1

    def mismatch_in_text(self, currentPos):
        """
        Determines the position of the first dismatch between the pattern and the text.
        :param currentPos: The current position in the text, int.
        :return: The position of the first dismatch between the pattern and the text, int,otherwise -1.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "ABC")
        >>> boyerMooreSearch.mismatch_in_text(0)
        2

        """
        for i in range(self.patLen - 1, -1, -1):
            if self.pattern[i] != self.text[currentPos + i]:
                return i
        return -1

    def bad_character_heuristic(self):
        """
        Finds all occurrences of the pattern in the text.
        :return: A list of all positions of the pattern in the text, list.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        >>> boyerMooreSearch.bad_character_heuristic()
        [0, 3]

        """
        if self.patLen == 0 or self.textLen < self.patLen:
            return []

        occurrences = []
        i = 0

        while i <= self.textLen - self.patLen:
            j = self.patLen - 1

            while j >= 0 and self.pattern[j] == self.text[i + j]:
                j -= 1

            if j < 0:
                occurrences.append(i)
                # Shift the pattern so that the next character in text aligns with the last occurrence of it in pattern
                # If we're at the end of the text, shift by 1, otherwise use bad character rule
                if i + self.patLen < self.textLen:
                    bad_char = self.text[i + self.patLen]
                    char_idx = self.match_in_pattern(bad_char)
                    i += self.patLen - char_idx
                else:
                    i += 1
            else:
                # Mismatch found at index j
                bad_char = self.text[i + j]
                # Find rightmost occurrence of bad_char in pattern before j
                char_idx = -1
                for k in range(j - 1, -1, -1):
                    if self.pattern[k] == bad_char:
                        char_idx = k
                        break
                
                i += max(1, j - char_idx)

        return occurrences
```