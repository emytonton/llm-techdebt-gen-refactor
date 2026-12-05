```python
import math

class DataStatistics4:
    """
    This is a class that performs advanced mathematical calculations and statistics, including correlation coefficient, skewness, kurtosis, and probability density function (PDF) for a normal distribution.
    """

    @staticmethod
    def _mean(data):
        """Calculate the arithmetic mean of a dataset."""
        return sum(data) / len(data) if data else 0.0

    @staticmethod
    def _pop_std(data, mean=None):
        """Calculate the population standard deviation of a dataset."""
        if not data:
            return 0.0
        if mean is None:
            mean = DataStatistics4._mean(data)
        variance = sum((x - mean) ** 2 for x in data) / len(data)
        return math.sqrt(variance)

    @staticmethod
    def correlation_coefficient(data1, data2):
        """
        Calculate the correlation coefficient of two sets of data.
        :param data1: The first set of data,list.
        :param data2: The second set of data,list.
        :return: The correlation coefficient, float.
        >>> DataStatistics4.correlation_coefficient([1, 2, 3], [4, 5, 6])
        0.9999999999999998
        """
        n = len(data1)
        if n != len(data2) or n == 0:
            return 0.0

        mean1 = DataStatistics4._mean(data1)
        mean2 = DataStatistics4._mean(data2)

        cov = sum((x - mean1) * (y - mean2) for x, y in zip(data1, data2)) / n
        std1 = DataStatistics4._pop_std(data1, mean1)
        std2 = DataStatistics4._pop_std(data2, mean2)

        if std1 == 0 or std2 == 0:
            return 0.0
        return cov / (std1 * std2)

    @staticmethod
    def skewness(data):
        """
        Calculate the skewness of a set of data.
        :param data: The input data list, list.
        :return: The skewness, float.
        >>> DataStatistics4.skewness([1, 2, 5])
        2.3760224064818463
        """
        n = len(data)
        if n < 3:
            return 0.0

        mean = DataStatistics4._mean(data)
        std_pop = DataStatistics4._pop_std(data, mean)
        if std_pop == 0:
            return 0.0

        sum_cubed = sum(((x - mean) / std_pop) ** 3 for x in data)
        return (n / ((n - 1) * (n - 2))) * sum_cubed

    @staticmethod
    def kurtosis(data):
        """
        Calculate the kurtosis of a set of data.
        :param data: The input data list, list.
        :return: The kurtosis, float.
        >>> DataStatistics4.kurtosis([1, 20,100])
        -1.5000000000000007
        """
        n = len(data)
        if n == 0:
            return 0.0

        mean = DataStatistics4._mean(data)
        std_pop = DataStatistics4._pop_std(data, mean)
        if std_pop == 0:
            return 0.0

        sum_fourth = sum(((x - mean) / std_pop) ** 4 for x in data)
        return (sum_fourth / n) - 3

    @staticmethod
    def pdf(data, mu, sigma):
        """
        Calculate the probability density function (PDF) of a set of data under a normal distribution.
        :param data: The input data list, list.
        :param mu: The mean of the normal distribution, float.
        :param sigma: The standard deviation of the normal distribution, float.
        :return: The probability density function (PDF), list.
        >>> DataStatistics4.pdf([1, 2, 3], 1, 1)
        [0.3989422804014327, 0.24197072451914337, 0.05399096651318806]
        """
        if sigma <= 0:
            return [0.0] * len(data)

        coeff = 1.0 / (sigma * math.sqrt(2 * math.pi))
        return [coeff * math.exp(-0.5 * ((x - mu) / sigma) ** 2) for x in data]
```