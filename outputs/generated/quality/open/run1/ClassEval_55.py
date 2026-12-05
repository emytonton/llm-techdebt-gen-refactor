class Manacher:
    """
    This is a class that implements a manacher algorithm to find the Longest palindromic substring in a given string.
    """

    def __init__(self, input_string: str) -> None:
        """
        Initializes the Manacher class with the given input_string.
        :param input_string: The input_string to be searched, str.
        """
        self.input_string = input_string

    def palindromic_length(self, center: int, diff: int, string: str) -> int:
        """
        Recursively calculates the length of the palindromic substring based on a given center, difference value, and input string.
        :param center: The center of the palindromic substring, int.
        :param diff: The difference between the center and the current position, int.
        :param string: The string to be searched, str.
        :return: The length of the palindromic substring, int.
        >>> manacher = Manacher('ababa')
        >>> manacher.palindromic_length(2, 1, 'a|b|a|b|a')
        2
        """
        # Base case: if the indices go out of the string boundaries
        if center - diff < 0 or center + diff >= len(string):
            return 0

        # If characters at the current difference match, recurse to check the next difference
        if string[center - diff] == string[center + diff]:
            return 1 + self.palindromic_length(center, diff + 1, string)

        return 0

    def palindromic_string(self) -> str:
        """
        Finds the longest palindromic substring in the given string.
        :return: The longest palindromic substring, str.
        >>> manacher = Manacher('ababaxse')
        >>> manacher.palindromic_string()
        'ababa'
        """
        if not self.input_string:
            return ""

        # Transform the string to handle even and odd length palindromes uniformly
        # Example: "aba" -> "|a|b|a|"
        transformed = '|' + '|'.join(self.input_string) + '|'
        n = len(transformed)
        p_radii = [0] * n
        center = 0
        right_boundary = 0

        for i in range(n):
            # Use the mirror property to initialize the radius
            if i < right_boundary:
                mirror = 2 * center - i
                p_radii[i] = min(right_boundary - i, p_radii[mirror])

            # Attempt to expand the palindrome around the current center i
            # We start checking from the current radius + 1
            p_radii[i] += self.palindromic_length(i, p_radii[i] + 1, transformed)

            # Update the center and right boundary if the palindrome extends further
            if i + p_radii[i] > right_boundary:
                center = i
                right_boundary = i + p_radii[i]

        # Find the maximum radius and its corresponding center
        max_len = max(p_radii)
        center_index = p_radii.index(max_len)

        # Map the transformed indices back to the original string indices
        # The start index in the original string is (center_index - max_len) // 2
        start = (center_index - max_len) // 2
        return self.input_string[start : start + max_len]
