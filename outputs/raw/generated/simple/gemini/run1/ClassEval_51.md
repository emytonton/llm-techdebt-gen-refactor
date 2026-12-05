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
        total = np.sum(matrix)
        if total == 0:
            return 0.0

        # Observed agreement (diagonal sum / total)
        p_o = np.sum(np.diag(matrix)) / total

        # Expected agreement
        row_sums = np.sum(matrix, axis=1)
        col_sums = np.sum(matrix, axis=0)
        p_e = np.sum(row_sums * col_sums) / (total ** 2)

        if p_e == 1.0:
            return 1.0

        return float((p_o - p_e) / (1 - p_e))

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
        matrix = np.array(testData, dtype=float)
        
        # Proportion of all assignments to each category j
        p_j = np.sum(matrix, axis=0) / (N * n)
        
        # Extent to which raters agree for the i-th subject
        # P_i = (1 / (n * (n - 1))) * (sum_{j=1}^{k} n_{ij}^2 - n)
        sum_nij_sq = np.sum(matrix ** 2, axis=1)
        p_i = (sum_nij_sq - n) / (n * (n - 1))
        
        # Mean of p_i across all subjects
        P_bar = np.mean(p_i)
        
        # Sum of squares of p_j
        P_e_bar = np.sum(p_j ** 2)
        
        if P_e_bar == 1.0:
            return 1.0
            
        kappa = (P_bar - P_e_bar) / (1 - P_e_bar)
        return float(kappa)
```