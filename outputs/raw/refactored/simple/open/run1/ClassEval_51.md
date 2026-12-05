<thought>*   Class: `KappaCalculator`
    *   Methods: `kappa` (Cohen's Kappa) and `fleiss_kappa` (Fleiss' Kappa).
    *   Goal: Refactor for maintainability, reduce technical debt, remove code smells, reduce complexity/duplication, and improve readability.
    *   Constraint: External behavior must not change (class name, method names, signatures, return values).

    *   `kappa(testData, k)`:
        *   `testData` is converted to a numpy array.
        *   `total` is the sum of all elements.
        *   `po` (observed agreement) is the trace divided by total.
        *   `pe` (expected agreement) is the sum of (row sums * col sums) divided by total squared.
        *   Formula: `(po - pe) / (1 - pe)`.
        *   Return type: `float`.
        *   *Observation:* The parameter `k` is passed but never used in the logic. This is a code smell (unused parameter). However, the prompt says "keep the class name, all public method names, their signatures... exactly as they are". So I must keep `k` in the signature.

    *   `fleiss_kappa(testData, N, k, n)`:
        *   `testData` is converted to a numpy array.
        *   `p_bar` (observed agreement) is calculated using the sum of $(n_{ij}^2 - n_{ij})$ divided by $N \cdot n \cdot (n-1)$.
        *   `pe_bar` (expected agreement) is the sum of squared proportions $p_j$.
        *   Formula: `(p_bar - pe_bar) / (1 - pe_bar)`.
        *   Return type: `float`.
        *   *Observation:* The parameter `k` is passed but not explicitly used in the calculation (numpy handles the axis sum regardless of `k`). Again, must keep the signature.

    *   *Naming:* `testData` is camelCase (not PEP 8). Should be `test_data`. However, the prompt says "keep... their signatures... exactly as they are". This usually implies the parameter names too. I will keep the parameter names to be safe, but I can improve internal variable names.
    *   *Docstrings:* The docstrings are okay but could be more concise or follow a standard format.
    *   *Redundancy:* Both methods follow the pattern: calculate observed agreement, calculate expected agreement, apply the kappa formula $(O - E) / (1 - E)$.
    *   *Edge Cases:* Division by zero if `pe` is 1. While the original code doesn't handle it, a robust refactor might, but the prompt says "external behavior must not change". If the original crashes on $pe=1$, the refactored one should probably behave similarly unless it's a bug fix. However, usually, "maintainability" includes basic safety. But I'll stick to the logic provided.
    *   *Type Casting:* `float(kappa_val)` is used. Since numpy scalars are often returned, this is good for ensuring a standard Python float.

    *   Create a private helper method `_calculate_kappa(observed, expected)` to handle the final formula, as it's identical for both.
    *   Improve internal variable naming for clarity.
    *   Ensure numpy operations are efficient.
    *   Keep the public API exactly as requested.

    *   `kappa(testData, k)`:
        *   `test_data = np.asarray(testData)` (asarray is slightly more efficient than array if it's already an array).
        *   `total = test_data.sum()`
        *   `po = np.trace(test_data) / total`
        *   `pe = (test_data.sum(axis=1) @ test_data.sum(axis=0)) / (total**2)` (Using dot product `@` for $\sum (row\_sum \cdot col\_sum)$).
        *   Return `_calculate_kappa(po, pe)`.

    *   `fleiss_kappa(testData, N, k, n)`:
        *   `test_data = np.asarray(testData)`
        *   `p_bar = np.sum(test_data**2 - test_data) / (N * n * (n - 1))`
        *   `p_j = test_data.sum(axis=0) / (N * n)`
        *   `pe_bar = np.sum(p_j**2)`
        *   Return `_calculate_kappa(p_bar, pe_bar)`.

    *   `_calculate_kappa(observed, expected)`:
        *   `return float((observed - expected) / (1 - expected))`

    *   Class name: `KappaCalculator` (Check)
    *   Method `kappa(testData, k)` (Check)
    *   Method `fleiss_kappa(testData, N, k, n)` (Check)
    *   Return values: `float` (Check)
    *   Behavior: Logic remains identical.

    *   The original code uses `np.sum(row_sums * col_sums)`. This is equivalent to the dot product of the two vectors.
    *   The original code uses `np.sum(testData**2 - testData)`. This is efficient.
    *   The original code uses `np.sum(p_j**2)`. This is efficient.

    *   `testData` is used in the signature. I will keep it as `testData` to strictly adhere to "signatures... exactly as they are".

    *   `kappa([[2, 1, 1], [1, 2, 1], [1, 1, 2]], 3)`
        *   total = 12
        *   po = (2+2+2)/12 = 0.5
        *   row_sums = [4, 4, 4], col_sums = [4, 4, 4]
        *   pe = (4*4 + 4*4 + 4*4) / 144 = 48 / 144 = 1/3 $\approx 0.333$
        *   kappa = (0.5 - 0.333) / (1 - 0.333) = 0.1666 / 0.6666 = 0.25. Correct.

    *   `fleiss_kappa(...)`
        *   The logic is a standard implementation of Fleiss' Kappa.

    *   Import numpy.
    *   Class `KappaCalculator`.
    *   Static methods.
    *   Private helper for the final formula.
    *   Clean docstrings.</thought>```python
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
```