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
        self.text = text
        self.pattern = pattern
        self.text_len = len(text)
        self.pat_len = len(pattern)
        
        # Pre-compute the bad character table to reduce complexity from O(m) to O(1) 
        # during the search phase.
        self._bad_char_table = {char: i for i, char in enumerate(pattern)}

    def match_in_pattern(self, char):
        """
        Finds the rightmost occurrence of a character in the pattern.
        :param char: The character to be searched for, str.
        :return: The index of the rightmost occurrence of the character in the pattern, int.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "AB")
        >>> boyerMooreSearch.match_in_pattern("A")
        0
        """
        return self._bad_char_table.get(char, -1)

    def mismatch_in_text(self, current_pos):
        """
        Determines the position of the first mismatch between the pattern and the text.
        In the Boyer-Moore algorithm, comparison is performed from right to left.
        :param current_pos: The current position in the text, int.
        :return: The position of the first mismatch between the pattern and the text, int, otherwise -1.
        >>> boyerMooreSearch = BoyerMooreSearch("ABAABA", "ABC")
        >>> boyerMooreSearch.mismatch_in_text(0)
        2
        """
        # Compare pattern and text from right to left
        for i in range(self.pat_len - 1, -1, -1):
            # The while loop in bad_character_heuristic ensures current_pos + i < self.text_len
            if self.text[current_pos + i] != self.pattern[i]:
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
        shift = 0
        
        while shift <= self.text_len - self.pat_len:
            mismatch_idx = self.mismatch_in_text(shift)
            
            if mismatch_idx == -1:
                # Pattern found
                occurrences.append(shift)
                # Shift the pattern by 1 to continue searching for other occurrences
                shift += 1
            else:
                # Bad character rule:
                # Find the character in the text that caused the mismatch
                bad_char = self.text[shift + mismatch_idx]
                # Find the rightmost occurrence of that character in the pattern
                last_occ = self.match_in_pattern(bad_char)
                # Shift the pattern to align the bad character in text with its rightmost occurrence in pattern
                # Use max(1, ...) to ensure the shift is always positive
                shift += max(1, mismatch_idx - last_occ)
                
        return occurrences
