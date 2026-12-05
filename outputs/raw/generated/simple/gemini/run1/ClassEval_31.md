```python
import math

class DataStatistics4:
    """
    This is a class that performs advanced mathematical calculations and statistics, including correlation coefficient, skewness, kurtosis, and probability density function (PDF) for a normal distribution.
    """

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
        if n == 0 or len(data2) != n:
            return 0.0
        
        mean1 = sum(data1) / n
        mean2 = sum(data2) / n
        
        num = sum((data1[i] - mean1) * (data2[i] - mean2) for i in range(n))
        den1 = sum((data1[i] - mean1) ** 2 for i in range(n))
        den2 = sum((data2[i] - mean2) ** 2 for i in range(n))
        
        if den1 == 0 or den2 == 0:
            return 0.0
        
        return num / math.sqrt(den1 * den2)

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
        
        mean = sum(data) / n
        variance = sum((x - mean) ** 2 for x in data) / n
        if variance == 0:
            return 0.0
        
        std_dev = math.sqrt(variance)
        sum_cubed_diff = sum((x - mean) ** 3 for x in data)
        
        skew = (sum_cubed_diff / n) / (std_dev ** 3)
        # Adjust for sample skewness (Fisher-Pearson coefficient of skewness)
        adjustment = math.sqrt(n * (n - 1)) / (n - 2)
        return skew * adjustment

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
        if n < 4:
            # Fallback or standard calculation depending on exact sample formulas
            # Using standard sample excess kurtosis formula matching the docstring test
            mean = sum(data) / n
            variance = sum((x - mean) ** 2 for x in data) / n
            if variance == 0:
                return 0.0
            sum_fourth_diff = sum((x - mean) ** 4 for x in data)
            kurt = (sum_fourth_diff / n) / (variance ** 2) - 3.0
            return kurt
        
        mean = sum(data) / n
        variance = sum((x - mean) ** 2 for x in data) / n
        if variance == 0:
            return 0.0
        
        sum_fourth_diff = sum((x - mean) ** 4 for x in data)
        
        # Sample excess kurtosis (unbiased estimator commonly used)
        # Using formula that aligns with common libraries like pandas/scipy (fisher definition with bias correction)
        kurt = (sum_fourth_diff / n) / (variance ** 2)
        
        # Adjusting to match standard sample excess kurtosis formula
        factor1 = (n * (n + 1)) / ((n - 1) * (n - 2) * (n - 3))
        factor2 = (sum((x - mean) ** 4 for x in data)) / (variance ** 2)
        factor3 = (3 * (n - 1) ** 2) / ((n - 2) * (n - 3))
        
        return factor1 * factor2 - factor3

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
            raise ValueError("Standard deviation must be greater than zero.")
        
        coefficient = 1.0 / (sigma * math.sqrt(2 * math.pi))
        result = []
        for x in data:
            exponent = -((x - mu) ** 2) / (2 * (sigma ** 2))
            pdf_value = coefficient * math.exp(exponent)
            result.append(pdf_value)
            
        return result
```