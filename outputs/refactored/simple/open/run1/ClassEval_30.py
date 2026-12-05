import numpy as np

class DataStatistics2:
    """
    This is a class for performing data statistics, supporting to get the sum, 
    minimum, maximum, variance, standard deviation, and correlation of a given dataset.
    """

    def __init__(self, data):
        """
        Initialize Data List
        :param data: list
        """
        self.data = np.array(data)

    def _calculate(self, func, precision=None):
        """
        Helper method to handle numpy calculations, float conversion, and optional rounding.
        """
        result = float(func(self.data))
        return round(result, precision) if precision is not None else result

    def get_sum(self):
        """
        Calculate the sum of data
        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_sum()
        10
        """
        return self._calculate(np.sum)

    def get_min(self):
        """
        Calculate the minimum value in the data
        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_min()
        1
        """
        return self._calculate(np.min)

    def get_max(self):
        """
        Calculate the maximum value in the data
        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_max()
        4
        """
        return self._calculate(np.max)

    def get_variance(self):
        """
        Calculate variance, accurate to two digits after the Decimal separator
        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_variance()
        1.25
        """
        return self._calculate(np.var, precision=2)

    def get_std_deviation(self):
        """
        Calculate standard deviation, accurate to two digits after the Decimal separator
        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_std_deviation()
        1.12
        """
        return self._calculate(np.std, precision=2)

    def get_correlation(self):
        """
        Calculate correlation
        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_correlation()
        1.0
        """
        # np.corrcoef returns a correlation matrix. 
        # For a 1D array, it returns the correlation of the array with itself.
        correlation_matrix = np.corrcoef(self.data)
        return float(correlation_matrix[0, 1])
