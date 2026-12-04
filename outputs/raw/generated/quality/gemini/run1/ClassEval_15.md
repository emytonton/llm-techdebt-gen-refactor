```python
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
        for i in range(self.patLen - 1, -1, -1):
            if self.pattern[i] == char:
                return i
        return -1

    def mismatch_in_text(self, currentPos):
        """
        Determines the position of the first mismatch between the pattern and the text.
        :param currentPos: The current position in the text, int.
        :return: The position of the first mismatch between the pattern and the text, int, otherwise -1.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "ABC")
        >>> boyerMooreSearch.mismatch_in_text(0)
        2
        """
        for i in range(self.patLen - 1, -1, -1):
            text_idx = currentPos + i
            if text_idx >= self.textLen:
                return i
            if self.pattern[i] != self.text[text_idx]:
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
        occurrences = []
        if self.patLen == 0 or self.textLen < self.patLen:
            return occurrences

        shift = 0
        while shift <= self.textLen - self.patLen:
            mismatch_idx = self.mismatch_in_text(shift)
            
            if mismatch_idx < 0:
                occurrences.append(shift)
                # Shift the pattern so that the next character in the text aligns 
                # with the last occurrence of it in the pattern, or shift by 1 if out of bounds.
                next_char_idx = shift + self.patLen
                if next_char_idx < self.textLen:
                    char_to_match = self.text[next_char_idx]
                    bad_char_idx = self.match_in_pattern(char_to_match)
                    shift += self.patLen - bad_char_idx
                else:
                    shift += 1
            else:
                bad_char = self.text[shift + mismatch_idx]
                pat_index = self.match_in_pattern(bad_char)
                
                # Calculate shift using bad character rule
                shift_amount = mismatch_idx - pat_index
                shift += max(1, shift_amount)

        return occurrences
```