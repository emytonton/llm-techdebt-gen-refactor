import math
from collections import Counter
from typing import List

class Statistics3:
    """
    This is a class that implements methods for calculating indicators such as 
    median, mode, correlation matrix, and Z-score in statistics.
    """

    @staticmethod
    def mean(data: List[float]) -> float:
        """
        calculates the mean of the given list.
        :param data: the given list, list.
        :return: the mean of the given list, float.
        >>> statistics3 = Statistics3()
        >>> statistics3.mean([1, 2, 3])
        2.0
        """
        return sum(data) / len(data)

    @staticmethod
    def median(data: List[float]) -> float:
        """
        calculates the median of the given list.
        :param data: the given list, list.
        :return: the median of the given list, float.
        >>> statistics3 = Statistics3()
        >>> statistics3.median([1, 2, 3, 4])
        2.5
        """
        sorted_data = sorted(data)
        n = len(sorted_data)
        mid = n // 2
        if n % 2 == 1:
            return float(sorted_data[mid])
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2.0

    @staticmethod
    def mode(data: List[float]) -> List[float]:
        """
        calculates the mode of the given list.
        :param data: the given list, list.
        :return: the mode of the given list, list.
        >>> statistics3 = Statistics3()
        >>> statistics3.mode([1, 2, 3, 3])
        [3]
        """
        counts = Counter(data)
        max_freq = max(counts.values())
        return [k for k, v in counts.items() if v == max_freq]

    @staticmethod
    def standard_deviation(data: List[float]) -> float:
        """
        calculates the standard deviation of the given list.
        :param data: the given list, list.
        :return: the standard deviation of the given list, float.
        >>> statistics3 = Statistics3()
        >>> statistics3.standard_deviation([1, 2, 3])
        1.0
        """
        mu = Statistics3.mean(data)
        variance = sum((x - mu)**2 for x in data) / (len(data) - 1)
        return math.sqrt(variance)

    @staticmethod
    def correlation(x: List[float], y: List[float]) -> float:
        """
        calculates the correlation of the given list.
        :param x: the given list, list.
        :param y: the given list, list.
        :return: the correlation of the given list, float.
        >>> statistics3 = Statistics3()
        >>> statistics3.correlation([1, 2, 3], [4, 5, 6])
        1.0
        """
        mu_x = Statistics3.mean(x)
        mu_y = Statistics3.mean(y)
        
        numerator = sum((xi - mu_x) * (yi - mu_y) for xi, yi in zip(x, y))
        sum_sq_x = sum((xi - mu_x)**2 for xi in x)
        sum_sq_y = sum((yi - mu_y)**2 for yi in y)
        denominator = math.sqrt(sum_sq_x * sum_sq_y)
        
        return numerator / denominator if denominator != 0 else 0.0

    @staticmethod
    def correlation_matrix(data: List[List[float]]) -> List[List[float]]:
        """
        calculates the correlation matrix of the given list.
        :param data: the given list, list.
        :return: the correlation matrix of the given list, list.
        >>> statistics3 = Statistics3()
        >>> statistics3.correlation_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        [[1.0, 1.0, 1.0], [1.0, 1.0, 1.0], [1.0, 1.0, 1.0]]
        """
        n = len(data)
        matrix = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                corr = Statistics3.correlation(data[i], data[j])
                matrix[i][j] = matrix[j][i] = corr
        return matrix

    @staticmethod
    def z_score(data: List[float]) -> List[float]:
        """
        calculates the z-score of the given list.
        :param data: the given list, list.
        :return: the z-score of the given list, list.
        >>> statistics3 = Statistics3()
        >>> statistics3.z_score([1, 2, 3, 4])
        [-1.161895003862225, -0.3872983346207417, 0.3872983346207417, 1.161895003862225]
        """
        mu = Statistics3.mean(data)
        sigma = Statistics3.standard_deviation(data)
        return [(x - mu) / sigma for x in data]
