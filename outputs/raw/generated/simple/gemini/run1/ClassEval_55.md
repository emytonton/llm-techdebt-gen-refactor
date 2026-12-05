```python
class Manacher:
    """
    This is a class that implements a manacher algorithm to find the Longest palindromic substring in a given string.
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
        :return: The length of the palindromic substring, int.
        >>> manacher = Manacher('ababa')
        >>> manacher.palindromic_length(2, 1, 'a|b|a|b|a')
        2

        """
        left = center - diff
        right = center + diff
        if left >= 0 and right < len(string) and string[left] == string[right]:
            return self.palindromic_length(center, diff + 1, string)
        return diff - 1

    def palindromic_string(self):
        """
        Finds the longest palindromic substring in the given string.
        :return: The longest palindromic substring, str.
        >>> manacher = Manacher('ababaxse')
        >>> manacher.palindromic_string()
        'ababa'

        """
        if not self.input_string:
            return ""

        # Transform the string by inserting '|' between each character
        transformed = "|".join(self.input_string)
        n = len(transformed)
        p = [0] * n
        center = 0
        right = 0
        max_len = 0
        best_center = 0

        for i in range(n):
            i_mirror = 2 * center - i

            if right > i:
                p[i] = min(right - i, p[i_mirror])
            else:
                p[i] = 0

            # Attempt to expand the palindrome centered at i
            # Using the recursive palindromic_length method
            # Note: diff is p[i] + 1 because the current character matches itself (diff = 1)
            length = self.palindromic_length(i, p[i] + 1, transformed)
            p[i] = length

            # If palindrome centered at i expand past right, adjust center and right
            if i + p[i] > right:
                center = i
                right = i + p[i]

            if p[i] > max_len:
                max_len = p[i]
                best_center = i

        start = (best_center - max_len) // 2
        return self.input_string[start:start + max_len]
```