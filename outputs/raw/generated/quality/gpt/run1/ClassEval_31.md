```python
import math


class DataStatistics4:
    """
    This is a class that performs advanced mathematical calculations and statistics,
    including correlation coefficient, skewness, kurtosis, and probability density
    function (PDF) for a normal distribution.
    """

    @staticmethod
    def correlation_coefficient(data1, data2):
        """
        Calculate the Pearson correlation coefficient of two sets of data.
        :param data1: The first set of data, list.
        :param data2: The second set of data, list.
        :return: The correlation coefficient, float.
        >>> DataStatistics4.correlation_coefficient([1, 2, 3], [4, 5, 6])
        0.9999999999999998
        """
        if len(data1) != len(data2):
            raise ValueError("Data sets must have the same length.")
        n = len(data1)
        if n == 0:
            return 0.0

        mean1 = sum(data1) / n
        mean2 = sum(data2) / n

        cov = sum((x - mean1) * (y - mean2) for x, y in zip(data1, data2))
        std1 = math.sqrt(sum((x - mean1) ** 2 for x in data1))
        std2 = math.sqrt(sum((y - mean2) ** 2 for y in data2))

        if std1 == 0 or std2 == 0:
            return 0.0

        return cov / (std1 * std2)

    @staticmethod
    def skewness(data):
        """
        Calculate the skewness of a set of data (adjusted Fisher-Pearson coefficient).
        :param data: The input data list, list.
        :return: The skewness, float.
        >>> DataStatistics4.skewness([1, 2, 5])
        2.3760224064818463
        """
        n = len(data)
        if n < 3:
            raise ValueError("At least 3 data points are required for skewness.")

        mean = sum(data) / n
        deviations = [x - mean for x in data]
        sum_sq = sum(d ** 2 for d in deviations)
        sum_cubed = sum(d ** 3 for d in deviations)

        # Population standard deviation
        pop_std = math.sqrt(sum_sq / n)
        if pop_std == 0:
            return 0.0

        # Adjusted Fisher-Pearson coefficient
        factor = n / ((n - 1) * (n - 2))
        return factor * sum_cubed / (pop_std ** 3)

    @staticmethod
    def kurtosis(data):
        """
        Calculate the excess kurtosis of a set of data (population formula).
        :param data: The input data list, list.
        :return: The kurtosis, float.
        >>> DataStatistics4.kurtosis([1, 20, 100])
        -1.5000000000000007
        """
        n = len(data)
        if n < 2:
            raise ValueError("At least 2 data points are required for kurtosis.")

        mean = sum(data) / n
        deviations = [x - mean for x in data]
        sum_sq = sum(d ** 2 for d in deviations)
        sum_fourth = sum(d ** 4 for d in deviations)

        if sum_sq == 0:
            return 0.0

        # Population excess kurtosis
        variance = sum_sq / n
        mean_fourth = sum_fourth / n
        return mean_fourth / (variance ** 2) - 3

    @staticmethod
    def pdf(data, mu, sigma):
        """
        Calculate the probability density function (PDF) of a set of data under
        a normal distribution.
        :param data: The input data list, list.
        :param mu: The mean of the normal distribution, float.
        :param sigma: The standard deviation of the normal distribution, float.
        :return: The probability density function (PDF), list.
        >>> DataStatistics4.pdf([1, 2, 3], 1, 1)
        [0.3989422804014327, 0.24197072451914337, 0.05399096651318806]
        """
        if sigma <= 0:
            raise ValueError("Standard deviation must be positive.")

        coeff = 1.0 / (sigma * math.sqrt(2 * math.pi))
        return [coeff * math.exp(-0.5 * ((x - mu) / sigma) ** 2) for x in data]
```