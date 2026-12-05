```python
import numpy as np


class DataStatistics2:
    """A class for performing data statistics, supporting sum, minimum, maximum,

    variance, standard deviation, and correlation of a given dataset.
    """

    def __init__(self, data):
        """Initialize Data List

        :param data: list or array-like
        """
        self.data = np.asarray(data, dtype=float)

    def get_sum(self):
        """Calculate the sum of data

        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_sum()
        10.0
        """
        return float(np.sum(self.data))

    def get_min(self):
        """Calculate the minimum value in the data

        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_min()
        1.0
        """
        return float(np.min(self.data))

    def get_max(self):
        """Calculate the maximum value in the data

        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_max()
        4.0
        """
        return float(np.max(self.data))

    def get_variance(self):
        """Calculate variance, accurate to two digits after the decimal separator

        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_variance()
        1.25
        """
        return round(float(np.var(self.data)), 2)

    def get_std_deviation(self):
        """Calculate standard deviation, accurate to two digits after the decimal separator

        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_std_deviation()
        1.12
        """
        return round(float(np.std(self.data)), 2)

    def get_correlation(self):
        """Calculate correlation

        :return: float
        >>> ds2 = DataStatistics2([1, 2, 3, 4])
        >>> ds2.get_correlation()
        1.0
        """
        if self.data.ndim == 1 or self.data.shape[1] == 1:
            return 1.0

        corr_matrix = np.corrcoef(self.data, rowvar=False)
        return float(corr_matrix[0, 1])
```