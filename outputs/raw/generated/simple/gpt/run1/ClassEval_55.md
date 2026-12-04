```python
class Manacher:
    """
    This is a class that implements Manacher's algorithm to find the longest palindromic substring in a given string.
    """

    def __init__(self, input_string) -> None:
        """
        Initializes the Manacher class with the given input_string.
        :param input_string: The input_string to be searched, str.
        """
        self.input_string = input_string

    def palindromic_length(self, center, diff, string):
        """
        Recursively calculates the length of the palindromic substring based on a given center, difference value, and input string.
        :param center: The center of the palindromic substring, int.
        :param diff: The difference between the center and the current position, int.
        :param string: The string to be searched, str.
        :return: The length of the palindromic substring (radius in transformed string), int.
        >>> manacher = Manacher('ababa')
        >>> manacher.palindromic_length(2, 1, 'a|b|a|b|a')
        2
        """
        # Base case: out of bounds or characters don't match
        if center - diff < 0 or center + diff >= len(string) or string[center - diff] != string[center + diff]:
            return diff - 1
        # Recursive step: expand further
        return self.palindromic_length(center, diff + 1, string)

    def palindromic_string(self):
        """
        Finds the longest palindromic substring in the given string.
        :return: The longest palindromic substring, str.
        >>> manacher = Manacher('ababaxse')
        >>> manacher.palindromic_string()
        'ababa'
        """
        s = self.input_string
        if not s:
            return ""

        # Transform the string with separators to handle even and odd lengths uniformly
        # We use '|' as separator and add it at both ends.
        transformed = '|' + '|'.join(s) + '|'
        n = len(transformed)
        # Array to store the radius of the palindrome centered at each position
        p = [0] * n
        center = 0  # Current center of the rightmost palindrome
        right = 0   # Right boundary of the rightmost palindrome

        for i in range(1, n - 1):
            mirror = 2 * center - i  # Mirror of i with respect to center

            # If i is within the right boundary, use the mirror's value
            if i < right:
                p[i] = min(right - i, p[mirror])

            # Attempt to expand palindrome centered at i
            while i - p[i] - 1 >= 0 and i + p[i] + 1 < n and transformed[i - p[i] - 1] == transformed[i + p[i] + 1]:
                p[i] += 1

            # If the expanded palindrome extends past right, update center and right
            if i + p[i] > right:
                center = i
                right = i + p[i]

        # Find the maximum radius and its center index
        max_len = max(p)
        center_index = p.index(max_len)

        # Convert back to original string indices
        start = (center_index - max_len) // 2
        return s[start:start + max_len]
```