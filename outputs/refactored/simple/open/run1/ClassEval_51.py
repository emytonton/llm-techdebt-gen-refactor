import numpy as np

class KappaCalculator:
    """
    A utility class to calculate Cohen's and Fleiss' kappa coefficients.
    """

    @staticmethod
    def kappa(testData, k):
        """
        Calculate the cohens kappa value of a k-dimensional matrix
        :param testData: The k-dimensional matrix that needs to calculate the cohens kappa value
        :param k: int, Matrix dimension
        :return: float, the cohens kappa value of the matrix
        >>> KappaCalculator.kappa([[2, 1, 1], [1, 2, 1], [1, 1, 2]], 3)
        0.25
        """
        data = np.asarray(testData)
        total = data.sum()
        
        if total == 0:
            return 0.0

        # Observed agreement (po): sum of diagonal elements / total sum
        po = np.trace(data) / total
        
        # Expected agreement (pe): sum of (row_sum * col_sum) / total^2
        row_sums = data.sum(axis=1)
        col_sums = data.sum(axis=0)
        pe = np.dot(row_sums, col_sums) / (total**2)
        
        return KappaCalculator._compute_kappa_index(po, pe)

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
        >>>                              [0, 2, 6, 4, 2],
        >>>                              [0, 0, 3, 5, 6],
        >>>                              [0, 3, 9, 2, 0],
        >>>                              [2, 2, 8, 1, 1],
        >>>                              [7, 7, 0, 0, 0],
        >>>                              [3, 2, 6, 3, 0],
        >>>                              [2, 5, 3, 2, 2],
        >>>                              [6, 5, 2, 1, 0],
        >>>                              [0, 2, 2, 3, 7]], 10, 5, 14)
        0.20993070442195522
        """
        data = np.asarray(testData)
        
        # Observed agreement (P_bar)
        # Formula: [1 / (N * n * (n - 1))] * sum_{i=1}^N sum_{j=1}^k (n_ij^2 - n_ij)
        sum_nij_sq_minus_nij = np.sum(data**2 - data)
        p_bar = sum_nij_sq_minus_nij / (N * n * (n - 1))
        
        # Expected agreement (Pe_bar)
        # Formula: sum_{j=1}^k p_j^2 where p_j = (sum_{i=1}^N n_ij) / (N * n)
        p_j = data.sum(axis=0) / (N * n)
        pe_bar = np.sum(p_j**2)
        
        return KappaCalculator._compute_kappa_index(p_bar, pe_bar)

    @staticmethod
    def _compute_kappa_index(observed, expected):
        """
        Helper method to apply the general kappa formula: (Po - Pe) / (1 - Pe)
        """
        if expected == 1.0:
            return 0.0
        return float((observed - expected) / (1 - expected))
