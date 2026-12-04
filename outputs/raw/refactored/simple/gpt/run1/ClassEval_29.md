```python
from collections import Counter
from typing import List, Sequence, Union

Number = Union[int, float]


class DataStatistics:
    """
    A class for performing basic statistical calculations on numerical data.

    Supports calculation of mean, median, and mode with consistent handling
    of edge cases and precision.
    """

    _PRECISION = 2
    _EMPTY_MEAN_MEDIAN = 0.0
    _EMPTY_MODE: List[Number] = []

    def _round_result(self, value: float) -> float:
        """Round a float value to the configured precision."""
        return round(value, self._PRECISION)

    def mean(self, data: Sequence[Number]) -> float:
        """
        Calculate the arithmetic mean of a dataset.

        Args:
            data: A sequence of numeric values (int or float).

        Returns:
            The mean value rounded to 2 decimal places, or 0.0 for empty data.

        Examples:
            >>> ds = DataStatistics()
            >>> ds.mean([1, 2, 3, 4, 5])
            3.0
            >>> ds.mean([])
            0.0
        """
        if not data:
            return self._EMPTY_MEAN_MEDIAN

        mean_val = sum(data) / len(data)
        return self._round_result(mean_val)

    def median(self, data: Sequence[Number]) -> float:
        """
        Calculate the median of a dataset.

        Args:
            data: A sequence of numeric values (int or float).

        Returns:
            The median value rounded to 2 decimal places, or 0.0 for empty data.

        Examples:
            >>> ds = DataStatistics()
            >>> ds.median([2, 5, 1, 3, 4])
            3.0
            >>> ds.median([])
            0.0
        """
        if not data:
            return self._EMPTY_MEAN_MEDIAN

        sorted_data = sorted(data)
        n = len(sorted_data)
        mid = n // 2

        if n % 2 == 1:
            median_val = sorted_data[mid]
        else:
            median_val = (sorted_data[mid - 1] + sorted_data[mid]) / 2

        return self._round_result(median_val)

    def mode(self, data: Sequence[Number]) -> List[Number]:
        """
        Calculate the mode(s) of a dataset.

        Args:
            data: A sequence of numeric values (int or float).

        Returns:
            A sorted list of the most frequent value(s). Returns empty list for empty data.

        Examples:
            >>> ds = DataStatistics()
            >>> ds.mode([2, 2, 3, 3, 4])
            [2, 3]
            >>> ds.mode([])
            []
        """
        if not data:
            return self._EMPTY_MODE

        counts = Counter(data)
        max_freq = max(counts.values())
        modes = [value for value, freq in counts.items() if freq == max_freq]
        return sorted(modes)
```