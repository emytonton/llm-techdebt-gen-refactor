```python
from collections import Counter
from typing import Any, List, Union


class DataStatistics:
    """
    A class for performing data statistics, supporting the calculation of the mean, median, and mode of a given data set.
    """

    def _validate_data(self, data: List[Any]) -> bool:
        """Check if the data list is empty."""
        return bool(data)

    def mean(self, data: List[Union[int, float]]) -> float:
        """
        Calculate the average value of a group of data, accurate to two digits after the decimal separator.
        :param data: list, data list
        :return: float, the mean value
        >>> ds = DataStatistics()
        >>> ds.mean([1, 2, 3, 4, 5])
        3.00
        """
        if not self._validate_data(data):
            return 0.0
        return round(sum(data) / len(data), 2)

    def median(self, data: List[Union[int, float]]) -> float:
        """
        Calculate the median of a group of data, accurate to two digits after the decimal separator.
        :param data: list, data list
        :return: float, the median value
        >>> ds = DataStatistics()
        >>> ds.median([2, 5, 1, 3, 4])
        3.00
        """
        if not self._validate_data(data):
            return 0.0
        
        sorted_data = sorted(data)
        n = len(sorted_data)
        mid = n // 2
        
        if n % 2 == 0:
            median_value = (sorted_data[mid - 1] + sorted_data[mid]) / 2.0
        else:
            median_value = float(sorted_data[mid])
            
        return round(median_value, 2)

    def mode(self, data: List[Any]) -> List[Any]:
        """
        Calculate the mode of a set of data.
        :param data: list, data list
        :return: list, the modes
        >>> ds = DataStatistics()
        >>> ds.mode([2, 2, 3, 3, 4])
        [2, 3]
        """
        if not self._validate_data(data):
            return []
            
        counts = Counter(data)
        max_freq = max(counts.values())
        
        return sorted(k for k, v in counts.items() if v == max_freq)
```