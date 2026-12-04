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
        # Convert to numpy array for easier computation
        matrix = np.array(testData, dtype=float)
        # Total number of observations
        total = np.sum(matrix)
        # Observed agreement: sum of diagonal / total
        p0 = np.trace(matrix) / total
        # Expected agreement: sum over categories of (row_total * col_total) / total^2
        row_totals = np.sum(matrix, axis=1)
        col_totals = np.sum(matrix, axis=0)
        pe = np.sum(row_totals * col_totals) / (total ** 2)
        # Cohen's kappa
        if pe == 1:
            return 0.0  # Avoid division by zero; if perfect expected agreement, kappa is 0 (or undefined, but typically 0)
        kappa_val = (p0 - pe) / (1 - pe)
        return kappa_val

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
        # Convert to numpy array
        data = np.array(testData, dtype=float)
        # Compute p_j: proportion of all assignments to category j
        # Total assignments = N * n
        total_assignments = N * n
        p_j = np.sum(data, axis=0) / total_assignments
        # Expected agreement PbarE = sum(p_j^2)
        PbarE = np.sum(p_j ** 2)
        # Compute P_i for each subject i
        # P_i = (1/(n*(n-1))) * sum_j n_ij*(n_ij - 1)
        # Note: n is the number of raters (constant per subject)
        n_raters = n
        # For each row, compute sum of n_ij*(n_ij-1)
        sum_nij_nij_minus1 = np.sum(data * (data - 1), axis=1)
        P_i = sum_nij_nij_minus1 / (n_raters * (n_raters - 1))
        # Mean of P_i
        Pbar = np.mean(P_i)
        # Fleiss' kappa
        if PbarE == 1:
            return 0.0
        kappa_val = (Pbar - PbarE) / (1 - PbarE)
        return kappa_val
```