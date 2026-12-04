```python
class Manacher:
    """
    his is a class that implements a manacher algorithm to find the Longest palindromic substring in a given string.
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
        next_diff = diff + 1
        left = center - next_diff
        right = center + next_diff
        if left < 0 or right >= len(string) or string[left] != string[right]:
            return diff
        return self.palindromic_length(center, next_diff, string)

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
        transformed = '|'.join(self.input_string)
        n = len(transformed)
        P = [0] * n
        center = 0
        right = 0
        for i in range(n):
            mirror = 2 * center - i
            if i < right:
                P[i] = min(right - i, P[mirror])
            else:
                P[i] = 0
            P[i] = self.palindromic_length(i, P[i], transformed)
            if i + P[i] > right:
                center = i
                right = i + P[i]
        max_len = 0
        max_center = 0
        for i in range(n):
            if P[i] > max_len:
                max_len = P[i]
                max_center = i
        start = (max_center - max_len) // 2
        end = (max_center + max_len) // 2 + 1
        return self.input_string[start:end]
```