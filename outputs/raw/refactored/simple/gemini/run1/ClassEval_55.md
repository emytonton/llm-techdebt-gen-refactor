```python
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
        left = center - diff
        right = center + diff
        if 0 <= left and right < len(string) and string[left] == string[right]:
            return self.palindromic_length(center, diff + 1, string)
        return diff - 1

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

        transformed = "|".join(self.input_string)
        n = len(transformed)
        p = [0] * n
        center = right = max_len = best_center = 0

        for i in range(n):
            i_mirror = 2 * center - i

            if right > i:
                p[i] = min(right - i, p[i_mirror])

            p[i] = self.palindromic_length(i, p[i] + 1, transformed)

            if i + p[i] > right:
                center, right = i, i + p[i]

            if p[i] > max_len:
                max_len, best_center = p[i], i

        start = (best_center - max_len) // 2
        return self.input_string[start:start + max_len]
```