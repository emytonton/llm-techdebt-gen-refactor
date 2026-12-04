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
        total_observations = np.sum(matrix)
        
        # Observed agreement (Po)
        observed_agreement = np.trace(matrix) / total_observations
        
        # Expected agreement (Pe)
        row_totals = np.sum(matrix, axis=1)
        col_totals = np.sum(matrix, axis=0)
        expected_agreement = np.sum(row_totals * col_totals) / (total_observations ** 2)
        
        # Cohen's Kappa
        if expected_agreement == 1:
            return 0.0
        return (observed_agreement - expected_agreement) / (1 - expected_agreement)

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
        total_assignments = N * n
        
        # Category proportions (p_j)
        category_proportions = np.sum(data, axis=0) / total_assignments
        
        # Expected agreement (PbarE)
        expected_agreement = np.sum(category_proportions ** 2)
        
        # Observed agreement per subject (P_i)
        # P_i = (1/(n*(n-1))) * sum_j n_ij*(n_ij - 1)
        n_raters = n
        sum_nij_nij_minus1 = np.sum(data * (data - 1), axis=1)
        subject_agreements = sum_nij_nij_minus1 / (n_raters * (n_raters - 1))
        
        # Mean observed agreement (Pbar)
        mean_observed_agreement = np.mean(subject_agreements)
        
        # Fleiss' Kappa
        if expected_agreement == 1:
            return 0.0
        return (mean_observed_agreement - expected_agreement) / (1 - expected_agreement)
```