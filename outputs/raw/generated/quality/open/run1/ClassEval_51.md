<thought>*   Class name: `KappaCalculator`
    *   Methods to implement: `kappa` (Cohen's Kappa) and `fleiss_kappa` (Fleiss' Kappa).
    *   Constraints: Follow PEP 8, maintainable code, no deep nesting, no unused variables, keep signatures unchanged.

    *   Input: `testData` (k-dimensional matrix), `k` (dimension).
    *   Context: Cohen's Kappa is typically for two raters. However, the docstring says "k-dimensional matrix" and the example `[[2, 1, 1], [1, 2, 1], [1, 1, 2]]` with `k=3` suggests a confusion matrix (contingency table) where rows are rater 1 and columns are rater 2.
    *   Formula for Cohen's Kappa: $\kappa = \frac{p_o - p_e}{1 - p_e}$
        *   $p_o$ (observed agreement): $\frac{\sum \text{diagonal elements}}{\text{total sum}}$
        *   $p_e$ (expected agreement): $\sum (\text{row sum}_i \times \text{col sum}_i) / (\text{total sum}^2)$
    *   Example check: `[[2, 1, 1], [1, 2, 1], [1, 1, 2]]`, $k=3$.
        *   Total sum $N = 2+1+1 + 1+2+1 + 1+1+2 = 12$.
        *   $p_o = (2+2+2) / 12 = 6/12 = 0.5$.
        *   Row sums: $[4, 4, 4]$.
        *   Col sums: $[4, 4, 4]$.
        *   $p_e = (4*4 + 4*4 + 4*4) / (12^2) = (16+16+16) / 144 = 48 / 144 = 1/3 \approx 0.333$.
        *   $\kappa = (0.5 - 0.333) / (1 - 0.333) = (1/6) / (2/3) = (1/6) * (3/2) = 3/12 = 0.25$.
        *   Matches the example!

    *   Input: `testData` (N x k matrix), `N` (samples), `k` (categories), `n` (raters).
    *   Context: Fleiss' Kappa is for multiple raters. The input matrix `testData` is usually a table where rows are subjects and columns are categories, and the value is the count of raters who assigned that category.
    *   Formula: $\kappa = \frac{\bar{P} - \bar{P}_e}{1 - \bar{P}_e}$
        *   $p_j = \frac{1}{Nn} \sum_{i=1}^N n_{ij}$ (proportion of all assignments to category $j$)
        *   $P_i = \frac{1}{n(n-1)} \sum_{j=1}^k (n_{ij}^2 - n_{ij})$ (extent to which raters agree for subject $i$)
        *   $\bar{P} = \frac{1}{N} \sum_{i=1}^N P_i$
        *   $\bar{P}_e = \sum_{j=1}^k p_j^2$
    *   Example check:
        *   `testData` is 10x5. $N=10, k=5, n=14$.
        *   Sum of all elements = $10 \times 14 = 140$.
        *   $p_j$ (column sums / 140):
            *   Col 0: $0+0+0+0+2+7+3+2+6+0 = 20 \implies p_0 = 20/140 = 1/7$
            *   Col 1: $0+2+0+3+2+7+2+5+5+2 = 28 \implies p_1 = 28/140 = 1/5$
            *   Col 2: $0+6+3+9+8+0+6+3+2+2 = 39 \implies p_2 = 39/140$
            *   Col 3: $0+4+5+2+1+0+3+2+1+3 = 21 \implies p_3 = 21/140 = 3/20$
            *   Col 4: $14+2+6+0+1+0+0+2+0+7 = 32 \implies p_4 = 32/140 = 8/35$
        *   $\bar{P}_e = (20^2 + 28^2 + 39^2 + 21^2 + 32^2) / 140^2 = (400 + 784 + 1521 + 441 + 1024) / 19600 = 4170 / 19600 \approx 0.212755$
        *   $P_i$ for each row:
            *   Row 0: $(14^2 - 14) / (14*13) = (196-14)/182 = 182/182 = 1.0$
            *   Row 1: $(2^2-2 + 6^2-6 + 4^2-4 + 2^2-2) / 182 = (2 + 30 + 12 + 2) / 182 = 46/182 \approx 0.2527$
            *   Row 2: $(3^2-3 + 5^2-5 + 6^2-6) / 182 = (6 + 20 + 30) / 182 = 56/182 \approx 0.3077$
            *   Row 3: $(3^2-3 + 9^2-9 + 2^2-2) / 182 = (6 + 72 + 2) / 182 = 80/182 \approx 0.4396$
            *   Row 4: $(2^2-2 + 2^2-2 + 8^2-8 + 1^2-1 + 1^2-1) / 182 = (2 + 2 + 56 + 0 + 0) / 182 = 60/182 \approx 0.3297$
            *   Row 5: $(7^2-7 + 7^2-7) / 182 = (42 + 42) / 182 = 84/182 \approx 0.4615$
            *   Row 6: $(3^2-3 + 2^2-2 + 6^2-6 + 3^2-3) / 182 = (6 + 2 + 30 + 6) / 182 = 44/182 \approx 0.2418$
            *   Row 7: $(2^2-2 + 5^2-5 + 3^2-3 + 2^2-2 + 2^2-2) / 182 = (2 + 20 + 6 + 2 + 2) / 182 = 32/182 \approx 0.1758$
            *   Row 8: $(6^2-6 + 5^2-5 + 2^2-2 + 1^2-1) / 182 = (30 + 20 + 2 + 0) / 182 = 52/182 \approx 0.2857$
            *   Row 9: $(2^2-2 + 2^2-2 + 3^2-3 + 7^2-7) / 182 = (2 + 2 + 6 + 42) / 182 = 52/182 \approx 0.2857$
        *   $\bar{P} = (182 + 46 + 56 + 80 + 60 + 84 + 44 + 32 + 52 + 52) / (10 * 182) = 688 / 1820 \approx 0.37802$
        *   $\kappa = (0.37802 - 0.212755) / (1 - 0.212755) = 0.165265 / 0.787245 \approx 0.20993$
        *   Matches the example!

    *   Use `numpy` for matrix operations to keep it clean.
    *   `kappa`:
        *   Convert `testData` to `np.array`.
        *   `total = np.sum(testData)`
        *   `po = np.trace(testData) / total`
        *   `row_sums = np.sum(testData, axis=1)`
        *   `col_sums = np.sum(testData, axis=0)`
        *   `pe = np.sum(row_sums * col_sums) / (total**2)`
        *   Return `(po - pe) / (1 - pe)`
    *   `fleiss_kappa`:
        *   Convert `testData` to `np.array`.
        *   `p_j = np.sum(testData, axis=0) / (N * n)`
        *   `pe = np.sum(p_j**2)`
        *   `row_sums_sq = np.sum(testData**2, axis=1)`
        *   `row_sums = np.sum(testData, axis=1)`
        *   `Pi = (row_sums_sq - row_sums) / (n * (n - 1))`
        *   `po = np.mean(Pi)`
        *   Return `(po - pe) / (1 - pe)`

    *   Check for division by zero (though not explicitly required by docstrings, it's good practice; however, for these specific examples, it's not an issue).
    *   Ensure the return types are floats.
    *   Verify PEP 8 (naming, spacing).

    *   `kappa` method:
        ```python
        data = np.array(testData)
        total = np.sum(data)
        po = np.trace(data) / total
        row_sums = np.sum(data, axis=1)
        col_sums = np.sum(data, axis=0)
        pe = np.sum(row_sums * col_sums) / (total**2)
        return float((po - pe) / (1 - pe))
        ```
    *   `fleiss_kappa` method:
        ```python
        data = np.array(testData)
        # p_j: proportion of all assignments to category j
        p_j = np.sum(data, axis=0) / (N * n)
        pe = np.sum(p_j**2)
        # P_i: extent to which raters agree for subject i
        # Formula: (sum(n_ij^2) - n) / (n * (n - 1))
        # Note: sum(n_ij^2 - n_ij) = sum(n_ij^2) - sum(n_ij) = sum(n_ij^2) - n
        row_sums_sq = np.sum(data**2, axis=1)
        pi = (row_sums_sq - n) / (n * (n - 1))
        po = np.mean(pi)
        return float((po - pe) / (1 - pe))
        ```

    *   `kappa` example: `[[2, 1, 1], [1, 2, 1], [1, 1, 2]]`, $k=3$.
        *   `total` = 12.
        *   `po` = 6/12 = 0.5.
        *   `row_sums` = [4, 4, 4], `col_sums` = [4, 4, 4].
        *   `pe` = (16+16+16)/144 = 48/144 = 1/3.
        *   `kappa` = (0.5 - 0.333) / (1 - 0.333) = 0.25. Correct.
    *   `fleiss_kappa` example:
        *   `p_j` = [20/140, 28/140, 39/140, 21/140, 32/140].
        *   `pe` = (400+784+1521+441+1024)/19600 = 4170/19600 = 0.212755.
        *   `pi` for row 0: (14^2 - 14) / (14*13) = 182/182 = 1.0.
        *   `pi` for row 1: (2^2+6^2+4^2+2^2 - 14) / 182 = (4+36+16+4-14)/182 = 46/182.
        *   `po` = (182+46+56+80+60+84+44+32+52+52) / (10 * 182) = 688/1820 = 0.37802.
        *   `kappa` = (0.37802 - 0.212755) / (1 - 0.212755) = 0.20993. Correct.

    *   Class name: `KappaCalculator` (Correct)
    *   Method names: `kappa`, `fleiss_kappa` (Correct)
    *   Signatures: `kappa(testData, k)`, `fleiss_kappa(testData, N, k, n)` (Correct)
    *   PEP 8: Yes.
    *   Maintainable: Yes.
    *   No deep nesting: Yes.
    *   No unused variables: Yes.

    *   Wait, in `fleiss_kappa`, the formula for $P_i$ is $\frac{1}{n(n-1)} \sum_{j=1}^k (n_{ij}^2 - n_{ij})$.
    *   $\sum_{j=1}^k (n_{ij}^2 - n_{ij}) = (\sum n_{ij}^2) - (\sum n_{ij})$.
    *   Since $\sum_{j=1}^k n_{ij} = n$ (the number of raters), the formula becomes $\frac{(\sum n_{ij}^2) - n}{n(n-1)}$.
    *   This is exactly what I implemented: `pi = (row_sums_sq - n) / (n * (n - 1))`.

    *   One detail: `kappa` takes `k` as an argument, but it's not strictly needed if we use `np.trace` and `np.sum`. However, the signature must be kept.

    *   Final check on `kappa` logic:
        Cohen's Kappa is usually for two raters. The input `testData` is a confusion matrix.
        $p_o = \frac{\sum C_{ii}}{N}$
        $p_e = \frac{1}{N^2} \sum_i (\text{row sum}_i \times \text{col sum}_i)$
        This is exactly what I have.</thought>```python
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
        data = np.array(testData)
        total_samples = np.sum(data)
        
        if total_samples == 0:
            return 0.0

        # Observed agreement: sum of diagonal elements divided by total samples
        po = np.trace(data) / total_samples

        # Expected agreement: sum of (row_sum * col_sum) / total_samples^2
        row_sums = np.sum(data, axis=1)
        col_sums = np.sum(data, axis=0)
        pe = np.sum(row_sums * col_sums) / (total_samples ** 2)

        if pe == 1:
            return 1.0
            
        return float((po - pe) / (1 - pe))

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
        data = np.array(testData)

        # p_j: proportion of all assignments which were to the j-th category
        # Sum of each column divided by total number of assignments (N * n)
        p_j = np.sum(data, axis=0) / (N * n)
        pe = np.sum(p_j ** 2)

        # P_i: extent to which raters agree for the i-th subject
        # Formula: [sum(n_ij^2) - n] / [n * (n - 1)]
        row_sums_sq = np.sum(data**2, axis=1)
        pi = (row_sums_sq - n) / (n * (n - 1))
        po = np.mean(pi)

        if pe == 1:
            return 1.0

        return float((po - pe) / (1 - pe))
```