```python
class Manacher:
    """
    Implements Manacher's algorithm to find the longest palindromic substring in a given string.
    """

    _SEPARATOR = '|'

    def __init__(self, input_string: str) -> None:
        """
        Initializes the Manacher class with the given input_string.
        :param input_string: The string to be searched for the longest palindromic substring.
        """
        self.input_string = input_string

    def palindromic_length(self, center: int, diff: int, string: str) -> int:
        """
        Calculates the length of the palindromic substring (radius in transformed string)
        based on a given center, difference value, and input string.

        :param center: The center index of the palindromic substring.
        :param diff: The initial difference (radius) between the center and the current position.
        :param string: The string to be searched (typically the transformed string).
        :return: The maximum radius of the palindrome centered at `center`.
        >>> manacher = Manacher('ababa')
        >>> manacher.palindromic_length(2, 1, 'a|b|a|b|a')
        2
        """
        n = len(string)
        # Expand outwards while characters match and bounds are valid
        while center - diff >= 0 and center + diff < n and string[center - diff] == string[center + diff]:
            diff += 1
        # Return the last valid radius
        return diff - 1

    def palindromic_string(self) -> str:
        """
        Finds the longest palindromic substring in the given string.

        :return: The longest palindromic substring.
        >>> manacher = Manacher('ababaxse')
        >>> manacher.palindromic_string()
        'ababa'
        """
        s = self.input_string
        if not s:
            return ""

        transformed = self._transform_string(s)
        radii = self._calculate_radii(transformed)
        max_radius, center_index = self._find_max_palindrome(radii)
        start_index = self._map_to_original_start(center_index, max_radius)

        return s[start_index:start_index + max_radius]

    def _transform_string(self, s: str) -> str:
        """
        Transforms the input string by inserting separators to handle even/odd lengths uniformly.
        Example: 'abba' -> '|a|b|b|a|'
        """
        return self._SEPARATOR + self._SEPARATOR.join(s) + self._SEPARATOR

    def _calculate_radii(self, transformed: str) -> list[int]:
        """
        Core Manacher's algorithm implementation. Computes the palindrome radius
        for every center in the transformed string in O(N) time.
        """
        n = len(transformed)
        radii = [0] * n
        center = 0  # Center of the rightmost palindrome found so far
        right = 0   # Right boundary of that palindrome (exclusive index of rightmost char + 1)

        for i in range(1, n - 1):
            mirror = 2 * center - i  # Mirror of i with respect to center

            # If i is within the current right boundary, use the mirror's value
            # as a starting point, bounded by the distance to the right edge.
            if i < right:
                radii[i] = min(right - i, radii[mirror])

            # Attempt to expand palindrome centered at i
            while (i - radii[i] - 1 >= 0 and
                   i + radii[i] + 1 < n and
                   transformed[i - radii[i] - 1] == transformed[i + radii[i] + 1]):
                radii[i] += 1

            # If palindrome centered at i expands past right, update center and right
            if i + radii[i] > right:
                center = i
                right = i + radii[i]

        return radii

    def _find_max_palindrome(self, radii: list[int]) -> tuple[int, int]:
        """
        Finds the maximum radius and its corresponding center index.
        """
        max_radius = max(radii)
        center_index = radii.index(max_radius)
        return max_radius, center_index

    def _map_to_original_start(self, center_index: int, max_radius: int) -> int:
        """
        Maps the center index and radius from the transformed string back to the
        start index in the original string.
        Formula derivation:
        Transformed index `center_index` corresponds to original index `center_index // 2`.
        The palindrome spans `max_radius` characters in transformed string.
        In original string, length is `max_radius`.
        Start index in transformed: `center_index - max_radius`.
        Start index in original: `(center_index - max_radius) // 2`.
        """
        return (center_index - max_radius) // 2
```