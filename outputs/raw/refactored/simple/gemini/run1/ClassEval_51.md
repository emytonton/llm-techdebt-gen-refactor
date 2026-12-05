```python
import numpy as np


class KappaCalculator:
    """A calculator for Cohen's and Fleiss' kappa coefficients."""

    @staticmethod
    def kappa(testData, k):
        """Calculate Cohen's kappa value for a k-dimensional confusion matrix.

        :param testData: The k-dimensional matrix for which to calculate Cohen's
        kappa
        :param k: int, Matrix dimension (retained for signature compatibility)
        :return: float, Cohen's kappa value of the matrix
        >>> KappaCalculator.kappa([[2, 1, 1], [1, 2, 1], [1, 1, 2]], 3)
        0.25
        """
        matrix = np.array(testData, dtype=float)
        total = np.sum(matrix)
        if total == 0:
            return 0.0

        p_o = np.trace(matrix) / total
        row_sums = np.sum(matrix, axis=1)
        col_sums = np.sum(matrix, axis=0)
        p_e = np.sum(row_sums * col_sums) / (total**2)

        if p_e == 1.0:
            return 1.0

        return float((p_o - p_e) / (1.0 - p_e))

    @staticmethod
    def fleiss_kappa(testData, N, k, n):
        """Calculate Fleiss' kappa value for an N x k rating matrix.

        :param testData: Input data matrix, N * k
        :param N: int, Number of samples
        :param k: int, Number of categories (retained for signature
        compatibility)
        :param n: int, Number of raters
        :return: float, Fleiss' kappa value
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
        matrix = np.array(testData, dtype=float)

        p_j = np.sum(matrix, axis=0) / (N * n)
        sum_nij_sq = np.sum(matrix**2, axis=1)
        p_i = (sum_nij_sq - n) / (n * (n - 1))

        P_bar = np.mean(p_i)
        P_e_bar = np.sum(p_j**2)

        if P_e_bar == 1.0:
            return 1.0

        return float((P_bar - P_e_bar) / (1.0 - P_e_bar))
```