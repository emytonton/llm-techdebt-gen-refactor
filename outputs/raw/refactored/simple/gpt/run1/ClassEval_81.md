```python
import math
from collections import Counter
from typing import List, Union

Number = Union[int, float]

class Statistics3:
    """
    A class that implements methods for calculating statistical indicators such as
    median, mode, mean, standard deviation, correlation, correlation matrix, and Z-score.
    """

    @staticmethod
    def median(data: List[Number]) -> float:
        """
        Calculate the median of the given list.

        :param data: The input list of numbers.
        :return: The median value as a float. Returns 0.0 for an empty list.
        """
        if not data:
            return 0.0

        sorted_data = sorted(data)
        n = len(sorted_data)
        mid = n // 2

        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2.0
        return float(sorted_data[mid])

    @staticmethod
    def mode(data: List[Number]) -> List[Number]:
        """
        Calculate the mode(s) of the given list.

        :param data: The input list of numbers.
        :return: A sorted list of mode values. Returns an empty list for empty input.
        """
        if not data:
            return []

        counts = Counter(data)
        max_count = max(counts.values())
        modes = [k for k, v in counts.items() if v == max_count]
        return sorted(modes)

    @staticmethod
    def mean(data: List[Number]) -> float:
        """
        Calculate the arithmetic mean of the given list.

        :param data: The input list of numbers.
        :return: The mean as a float. Returns 0.0 for an empty list.
        """
        if not data:
            return 0.0
        return Statistics3._mean(data)

    @staticmethod
    def _mean(data: List[Number]) -> float:
        """Internal helper: assumes data is non-empty."""
        return sum(data) / len(data)

    @staticmethod
    def standard_deviation(data: List[Number]) -> float:
        """
        Calculate the sample standard deviation of the given list.

        :param data: The input list of numbers.
        :return: The standard deviation as a float. Returns 0.0 for lists with fewer than 2 elements.
        """
        n = len(data)
        if n < 2:
            return 0.0
        mean_val = Statistics3._mean(data)
        return Statistics3._standard_deviation(data, mean_val)

    @staticmethod
    def _standard_deviation(data: List[Number], mean_val: float) -> float:
        """Internal helper: assumes len(data) >= 2."""
        variance = sum((x - mean_val) ** 2 for x in data) / (len(data) - 1)
        return math.sqrt(variance)

    @staticmethod
    def correlation(x: List[Number], y: List[Number]) -> float:
        """
        Calculate the Pearson correlation coefficient between two lists.

        :param x: First list of numbers.
        :param y: Second list of numbers.
        :return: Correlation coefficient as a float. Returns 0.0 if lengths differ or are < 2,
                 or if either standard deviation is zero.
        """
        if len(x) != len(y) or len(x) < 2:
            return 0.0

        mean_x = Statistics3._mean(x)
        mean_y = Statistics3._mean(y)
        std_x = Statistics3._standard_deviation(x, mean_x)
        std_y = Statistics3._standard_deviation(y, mean_y)

        if std_x == 0 or std_y == 0:
            return 0.0

        cov = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y)) / (len(x) - 1)
        return cov / (std_x * std_y)

    @staticmethod
    def correlation_matrix(data: List[List[Number]]) -> List[List[float]]:
        """
        Calculate the correlation matrix for a list of lists.

        :param data: A list of numerical lists (each list represents a variable).
        :return: A 2D list (matrix) of correlation coefficients.
        """
        n = len(data)
        if n == 0:
            return []

        # Precompute means and standard deviations for each variable
        means = [Statistics3._mean(var) for var in data]
        stds = [
            Statistics3._standard_deviation(var, means[i]) if len(var) >= 2 else 0.0
            for i, var in enumerate(data)
        ]

        matrix = [[0.0] * n for _ in range(n)]
        for i in range(n):
            matrix[i][i] = 1.0  # Diagonal is always 1.0
            for j in range(i + 1, n):
                if stds[i] == 0 or stds[j] == 0:
                    corr = 0.0
                else:
                    cov = sum(
                        (xi - means[i]) * (yi - means[j])
                        for xi, yi in zip(data[i], data[j])
                    ) / (len(data[i]) - 1)
                    corr = cov / (stds[i] * stds[j])
                matrix[i][j] = corr
                matrix[j][i] = corr
        return matrix

    @staticmethod
    def z_score(data: List[Number]) -> List[float]:
        """
        Calculate the Z-scores for the given list.

        :param data: The input list of numbers.
        :return: A list of Z-scores. Returns a list of zeros if length < 2 or std dev is zero.
        """
        n = len(data)
        if n < 2:
            return [0.0] * n

        mean_val = Statistics3._mean(data)
        std_val = Statistics3._standard_deviation(data, mean_val)

        if std_val == 0:
            return [0.0] * n

        return [(x - mean_val) / std_val for x in data]
```