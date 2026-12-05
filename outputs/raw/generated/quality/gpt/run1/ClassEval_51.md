```python
import numpy as np

class KappaCalculator:
    """
    This is a class as KappaCalculator, supporting to calculate Cohen's and Fleiss' kappa coefficient.
    """

    @staticmethod
    def kappa(testData, k):
        """
        Calculate the cohens kappa value of a k-dimensional matrix
        :param testData: The k-dimensional matrix that needs to calculate the cohens kappa value
        :param k: int, Matrix dimension
        :return:float, the cohens kappa value of the matrix
        >>> KappaCalculator.kappa([[2, 1, 1], [1, 2, 1], [1, 1, 2]], 3)
        0.25
        """
        matrix = np.array(testData, dtype=float)
        total = matrix.sum()
        if total == 0:
            return 0.0

        # Observed agreement
        po = np.trace(matrix) / total

        # Expected agreement
        row_sums = matrix.sum(axis=1)
        col_sums = matrix.sum(axis=0)
        pe = np.sum(row_sums * col_sums) / (total ** 2)

        if 1 - pe == 0:
            return 0.0
        return (po - pe) / (1 - pe)

    @staticmethod
    def fleiss_kappa(testData, N, k, n):
        """
        Calculate the fliss kappa value of an N * k matrix
        :param testData: Input data matrix, N * k
        :param N: int, Number of samples
        :param k: int, Number of categories
        :param n: int, Number of raters
        :return: float, fleiss kappa value
        >>> KappaCalculator.fleiss_kappa([[0, 0, 0, 0, 14],
        ...                              [0, 2, 6, 4, 2],
        ...                              [0, 0, 3, 5, 6],
        ...                              [0, 3, 9, 2, 0],
        ...                              [2, 2, 8, 1, 1],
        ...                              [7, 7, 0, 0, 0],
        ...                              [3, 2, 6, 3, 0],
        ...                              [2, 5, 3, 2, 2],
        ...                              [6, 5, 2, 1, 0],
        ...                              [0, 2, 2, 3, 7]], 10, 5, 14)
        0.20993070442195522
        """
        data = np.array(testData, dtype=float)
        # Proportion of agreement for each subject
        # p_i = (1/(n*(n-1))) * sum_j (n_ij * (n_ij - 1))
        numerator = np.sum(data * (data - 1), axis=1)
        denominator = n * (n - 1)
        p_i = numerator / denominator
        P_bar = np.mean(p_i)

        # Proportion of all ratings in each category
        # p_j = (1/(N*n)) * sum_i n_ij
        p_j = data.sum(axis=0) / (N * n)
        P_e_bar = np.sum(p_j ** 2)

        if 1 - P_e_bar == 0:
            return 0.0
        return (P_bar - P_e_bar) / (1 - P_e_bar)
```