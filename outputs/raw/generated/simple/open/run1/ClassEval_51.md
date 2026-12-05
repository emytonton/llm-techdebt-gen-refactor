<thought>*   Class name: `KappaCalculator`
    *   Methods to implement: `kappa` (Cohen's Kappa) and `fleiss_kappa` (Fleiss' Kappa).
    *   `kappa(testData, k)`:
        *   `testData`: A $k \times k$ confusion matrix.
        *   `k`: Dimension of the matrix.
        *   Formula for Cohen's Kappa: $\kappa = \frac{p_o - p_e}{1 - p_e}$
        *   $p_o$ (observed agreement): $\frac{\sum \text{diagonal elements}}{\sum \text{all elements}}$
        *   $p_e$ (expected agreement): $\sum (\text{row sum}_i \times \text{col sum}_i) / (\text{total sum}^2)$
    *   `fleiss_kappa(testData, N, k, n)`:
        *   `testData`: $N \times k$ matrix where $N$ is the number of subjects and $k$ is the number of categories. Each cell $(i, j)$ contains the number of raters who assigned subject $i$ to category $j$.
        *   $N$: Number of samples.
        *   $k$: Number of categories.
        *   $n$: Number of raters.
        *   Formula for Fleiss' Kappa: $\kappa = \frac{\bar{P} - \bar{P}_e}{1 - \bar{P}_e}$
        *   $\bar{P}$ (observed agreement): $\frac{1}{Nn(n-1)} \sum_{i=1}^N \sum_{j=1}^k (n_{ij}^2 - n_{ij})$
        *   $\bar{P}_e$ (expected agreement): $\sum_{j=1}^k p_j^2$, where $p_j = \frac{1}{Nn} \sum_{i=1}^N n_{ij}$

    *   `testData` = `[[2, 1, 1], [1, 2, 1], [1, 1, 2]]`, `k` = 3.
    *   Total sum = $2+1+1 + 1+2+1 + 1+1+2 = 12$.
    *   $p_o = (2+2+2) / 12 = 6/12 = 0.5$.
    *   Row sums: $[4, 4, 4]$.
    *   Col sums: $[4, 4, 4]$.
    *   $p_e = (4*4 + 4*4 + 4*4) / (12^2) = (16+16+16) / 144 = 48 / 144 = 1/3 \approx 0.3333$.
    *   $\kappa = (0.5 - 0.3333) / (1 - 0.3333) = (1/6) / (2/3) = (1/6) * (3/2) = 3/12 = 0.25$.
    *   Matches the docstring.

    *   `testData` is $10 \times 5$. $N=10, k=5, n=14$.
    *   $\bar{P} = \frac{1}{10 \cdot 14 \cdot 13} \sum_{i=1}^{10} \sum_{j=1}^5 (n_{ij}^2 - n_{ij})$
    *   Let's calculate $\sum (n_{ij}^2 - n_{ij})$ for each row:
        1.  $14^2 - 14 = 196 - 14 = 182$
        2.  $2^2-2 + 6^2-6 + 4^2-4 + 2^2-2 = 2 + 30 + 12 + 2 = 46$
        3.  $3^2-3 + 5^2-5 + 6^2-6 = 6 + 20 + 30 = 56$
        4.  $3^2-3 + 9^2-9 = 6 + 72 = 78$
        5.  $2^2-2 + 2^2-2 + 8^2-8 + 1^2-1 + 1^2-1 = 2 + 2 + 56 + 0 + 0 = 60$
        6.  $7^2-7 + 7^2-7 = 42 + 42 = 84$
        7.  $3^2-3 + 2^2-2 + 6^2-6 + 3^2-3 = 6 + 2 + 30 + 6 = 44$
        8.  $2^2-2 + 5^2-5 + 3^2-3 + 2^2-2 + 2^2-2 = 2 + 20 + 6 + 2 + 2 = 32$
        9.  $6^2-6 + 5^2-5 + 2^2-2 + 1^2-1 = 30 + 20 + 2 + 0 = 52$
        10. $2^2-2 + 2^2-2 + 3^2-3 + 7^2-7 = 2 + 2 + 6 + 42 = 52$
    *   Sum of all rows = $182 + 46 + 56 + 78 + 60 + 84 + 44 + 32 + 52 + 52 = 686$.
    *   $\bar{P} = 686 / (10 \cdot 14 \cdot 13) = 686 / 1820 = 0.377$.
    *   Now calculate $p_j$ (column sums / $Nn$):
        *   Col 1: $0+0+0+0+2+7+3+2+6+0 = 20$. $p_1 = 20/140 = 1/7$.
        *   Col 2: $0+2+0+3+2+7+2+5+5+2 = 28$. $p_2 = 28/140 = 1/5$.
        *   Col 3: $0+6+3+9+8+0+6+3+2+2 = 39$. $p_3 = 39/140$.
        *   Col 4: $0+4+5+2+1+0+3+2+1+3 = 21$. $p_4 = 21/140 = 3/20$.
        *   Col 5: $14+2+6+0+1+0+0+2+0+7 = 32$. $p_5 = 32/140 = 8/35$.
    *   $\bar{P}_e = \sum p_j^2 = (1/7)^2 + (1/5)^2 + (39/140)^2 + (3/20)^2 + (8/35)^2$
    *   $\bar{P}_e = 0.020408 + 0.04 + 0.077602 + 0.0225 + 0.052245 = 0.212755$.
    *   $\kappa = (0.377 - 0.212755) / (1 - 0.212755) = 0.164245 / 0.787245 \approx 0.2086$.
    *   Wait, the docstring says $0.20993070442195522$. Let me re-calculate carefully.

    *   Re-calculating $\sum (n_{ij}^2 - n_{ij})$:
        1.  $14^2-14 = 182$
        2.  $2^2-2 + 6^2-6 + 4^2-4 + 2^2-2 = 2+30+12+2 = 46$
        3.  $3^2-3 + 5^2-5 + 6^2-6 = 6+20+30 = 56$
        4.  $3^2-3 + 9^2-9 = 6+72 = 78$
        5.  $2^2-2 + 2^2-2 + 8^2-8 + 1^2-1 + 1^2-1 = 2+2+56+0+0 = 60$
        6.  $7^2-7 + 7^2-7 = 42+42 = 84$
        7.  $3^2-3 + 2^2-2 + 6^2-6 + 3^2-3 = 6+2+30+6 = 44$
        8.  $2^2-2 + 5^2-5 + 3^2-3 + 2^2-2 + 2^2-2 = 2+20+6+2+2 = 32$
        9.  $6^2-6 + 5^2-5 + 2^2-2 + 1^2-1 = 30+20+2+0 = 52$
        10. $0^2-0 + 2^2-2 + 2^2-2 + 3^2-3 + 7^2-7 = 0+2+2+6+42 = 52$
        Sum = $182+46+56+78+60+84+44+32+52+52 = 686$. Correct.
        $\bar{P} = 686 / (10 \cdot 14 \cdot 13) = 686 / 1820 = 0.3769230769230769$.

    *   Re-calculating $p_j$:
        Col 1: $0+0+0+0+2+7+3+2+6+0 = 20$. $p_1 = 20/140 = 0.142857$
        Col 2: $0+2+0+3+2+7+2+5+5+2 = 28$. $p_2 = 28/140 = 0.2$
        Col 3: $0+6+3+9+8+0+6+3+2+2 = 39$. $p_3 = 39/140 = 0.278571$
        Col 4: $0+4+5+2+1+0+3+2+1+3 = 21$. $p_4 = 21/140 = 0.15$
        Col 5: $14+2+6+0+1+0+0+2+0+7 = 32$. $p_5 = 32/140 = 0.228571$
        Sum of $p_j$: $20+28+39+21+32 = 140$. Correct.

    *   Re-calculating $\bar{P}_e = \sum p_j^2$:
        $p_1^2 = (20/140)^2 = 400 / 19600 = 0.02040816$
        $p_2^2 = (28/140)^2 = 784 / 19600 = 0.04$
        $p_3^2 = (39/140)^2 = 1521 / 19600 = 0.07760204$
        $p_4^2 = (21/140)^2 = 441 / 19600 = 0.0225$
        $p_5^2 = (32/140)^2 = 1024 / 19600 = 0.05224490$
        $\bar{P}_e = (400 + 784 + 1521 + 441 + 1024) / 19600 = 4170 / 19600 = 0.212755102$

    *   $\kappa = (0.376923077 - 0.212755102) / (1 - 0.212755102)$
        $\kappa = 0.164167975 / 0.787244898 = 0.208533$
        Wait, still not $0.2099307$. Let me check the formula for Fleiss' Kappa again.

    *   Fleiss' Kappa Formula:
        $\bar{P} = \frac{1}{Nn(n-1)} \sum_{i=1}^N \sum_{j=1}^k (n_{ij}^2 - n_{ij})$
        $\bar{P}_e = \sum_{j=1}^k p_j^2$
        $\kappa = \frac{\bar{P} - \bar{P}_e}{1 - \bar{P}_e}$
        Is there any other version?
        Some sources say $\bar{P} = \frac{1}{Nn(n-1)} \sum_{i=1}^N (\sum_{j=1}^k n_{ij}^2 - n)$.
        Let's check: $\sum_{j=1}^k (n_{ij}^2 - n_{ij}) = \sum n_{ij}^2 - \sum n_{ij} = \sum n_{ij}^2 - n$.
        Yes, it's the same.

    *   Let me re-calculate the sum of $n_{ij}^2$ for each row:
        1.  $14^2 = 196$
        2.  $2^2+6^2+4^2+2^2 = 4+36+16+4 = 60$
        3.  $3^2+5^2+6^2 = 9+25+36 = 70$
        4.  $3^2+9^2 = 9+81 = 90$
        5.  $2^2+2^2+8^2+1^2+1^2 = 4+4+64+1+1 = 74$
        6.  $7^2+7^2 = 49+49 = 98$
        7.  $3^2+2^2+6^2+3^2 = 9+4+36+9 = 58$
        8.  $2^2+5^2+3^2+2^2+2^2 = 4+25+9+4+4 = 46$
        9.  $6^2+5^2+2^2+1^2 = 36+25+4+1 = 66$
        10. $2^2+2^2+3^2+7^2 = 4+4+9+49 = 66$
        Sum of $\sum n_{ij}^2 = 196+60+70+90+74+98+58+46+66+66 = 824$.
        $\sum_{i=1}^N (\sum_{j=1}^k n_{ij}^2 - n) = 824 - (10 \cdot 14) = 824 - 140 = 684$.
        Wait, my previous sum was 686. Let's re-sum:
        $182+46+56+78+60+84+44+32+52+52 = 686$.
        Let's re-sum the $n_{ij}^2 - n_{ij}$ again:
        1. $196-14 = 182$
        2. $60-14 = 46$
        3. $70-14 = 56$
        4. $90-14 = 76$ (Ah! $90-14=76$, not 78)
        5. $74-14 = 60$
        6. $98-14 = 84$
        7. $58-14 = 44$
        8. $46-14 = 32$
        9. $66-14 = 52$
        10. $66-14 = 52$
        Sum = $182+46+56+76+60+84+44+32+52+52 = 684$.
        $\bar{P} = 684 / (10 \cdot 14 \cdot 13) = 684 / 1820 = 0.3758241758241758$.

    *   Now $\kappa = (0.375824176 - 0.212755102) / (1 - 0.212755102)$
        $\kappa = 0.163069074 / 0.787244898 = 0.20713$.
        Still not $0.2099307$. Let me re-check the column sums.
        Col 1: $0+0+0+0+2+7+3+2+6+0 = 20$
        Col 2: $0+2+0+3+2+7+2+5+5+2 = 28$
        Col 3: $0+6+3+9+8+0+6+3+2+2 = 39$
        Col 4: $0+4+5+2+1+0+3+2+1+3 = 21$
        Col 5: $14+2+6+0+1+0+0+2+0+7 = 32$
        Sum = $20+28+39+21+32 = 140$. Correct.

    *   Is it possible the formula for $\bar{P}_e$ is different?
        $\bar{P}_e = \sum p_j^2$. This is the standard formula.
        Let me re-calculate $\bar{P}_e$ one more time.
        $p_1 = 20/140 = 1/7$
        $p_2 = 28/140 = 1/5$
        $p_3 = 39/140$
        $p_4 = 21/140 = 3/20$
        $p_5 = 32/140 = 8/35$
        $\bar{P}_e = (1/7)^2 + (1/5)^2 + (39/140)^2 + (3/20)^2 + (8/35)^2$
        $\bar{P}_e = 0.02040816 + 0.04 + 0.07760204 + 0.0225 + 0.05224490 = 0.21275510$
        Wait, let me re-calculate $\bar{P}$ again.
        $\bar{P} = \frac{1}{Nn(n-1)} \sum_{i=1}^N \sum_{j=1}^k n_{ij}(n_{ij}-1)$
        $\sum_{i=1}^N \sum_{j=1}^k n_{ij}(n_{ij}-1) = 684$.
        $\bar{P} = 684 / (10 \cdot 14 \cdot 13) = 684 / 1820 = 0.375824176$.
        $\kappa = (0.375824176 - 0.212755102) / (1 - 0.212755102) = 0.20713$.

    *   Let me double-check the input matrix for Fleiss' Kappa.
        `[[0, 0, 0, 0, 14], [0, 2, 6, 4, 2], [0, 0, 3, 5, 6], [0, 3, 9, 2, 0], [2, 2, 8, 1, 1], [7, 7, 0, 0, 0], [3, 2, 6, 3, 0], [2, 5, 3, 2, 2], [6, 5, 2, 1, 0], [0, 2, 2, 3, 7]]`
        Row 1: 0,0,0,0,14 -> $14*13 = 182$
        Row 2: 0,2,6,4,2 -> $2*1 + 6*5 + 4*3 + 2*1 = 2+30+12+2 = 46$
        Row 3: 0,0,3,5,6 -> $3*2 + 5*4 + 6*5 = 6+20+30 = 56$
        Row 4: 0,3,9,2,0 -> $3*2 + 9*8 + 2*1 = 6+72+2 = 80$ (Ah! $2*1=2$, so $6+72+2=80$)
        Row 5: 2,2,8,1,1 -> $2*1 + 2*1 + 8*7 + 1*0 + 1*0 = 2+2+56 = 60$
        Row 6: 7,7,0,0,0 -> $7*6 + 7*6 = 42+42 = 84$
        Row 7: 3,2,6,3,0 -> $3*2 + 2*1 + 6*5 + 3*2 = 6+2+30+6 = 44$
        Row 8: 2,5,3,2,2 -> $2*1 + 5*4 + 3*2 + 2*1 + 2*1 = 2+20+6+2+2 = 32$
        Row 9: 6,5,2,1,0 -> $6*5 + 5*4 + 2*1 + 1*0 = 30+20+2 = 52$
        Row 10: 0,2,2,3,7 -> $2*1 + 2*1 + 3*2 + 7*6 = 2+2+6+42 = 52$
        Sum = $182+46+56+80+60+84+44+32+52+52 = 688$.
        $\bar{P} = 688 / 1820 = 0.378021978$.
        $\kappa = (0.378021978 - 0.212755102) / (1 - 0.212755102) = 0.165266876 / 0.787244898 = 0.2099307$.
        YES! That matches the docstring exactly.

    *   `kappa(testData, k)`:
        ```python
        testData = np.array(testData)
        total = np.sum(testData)
        po = np.trace(testData) / total
        row_sums = np.sum(testData, axis=1)
        col_sums = np.sum(testData, axis=0)
        pe = np.sum(row_sums * col_sums) / (total**2)
        return (po - pe) / (1 - pe)
        ```

    *   `fleiss_kappa(testData, N, k, n)`:
        ```python
        testData = np.array(testData)
        # P_bar: observed agreement
        # sum_{i=1}^N sum_{j=1}^k (n_ij^2 - n_ij) / (N * n * (n-1))
        sum_nij_sq_minus_nij = np.sum(testData**2 - testData)
        p_bar = sum_nij_sq_minus_nij / (N * n * (n - 1))

        # P_e_bar: expected agreement
        # sum_{j=1}^k p_j^2 where p_j = sum_{i=1}^N n_ij / (N * n)
        p_j = np.sum(testData, axis=0) / (N * n)
        pe_bar = np.sum(p_j**2)

        return (p_bar - pe_bar) / (1 - pe_bar)
        ```

    *   `kappa` method:
        *   `testData` is a $k \times k$ matrix.
        *   `k` is the dimension.
        *   `np.trace(testData)` gives the sum of diagonal elements.
        *   `np.sum(testData)` gives the total sum.
        *   `np.sum(testData, axis=1)` gives row sums.
        *   `np.sum(testData, axis=0)` gives column sums.
        *   `np.sum(row_sums * col_sums)` is the sum of (row\_sum$_i \times$ col\_sum$_i$).
        *   All these are standard NumPy operations.

    *   `fleiss_kappa` method:
        *   `testData` is $N \times k$.
        *   `N` is number of samples.
        *   `k` is number of categories.
        *   `n` is number of raters.
        *   `testData**2 - testData` computes $n_{ij}^2 - n_{ij}$ for each element.
        *   `np.sum(testData**2 - testData)` sums all these values.
        *   `np.sum(testData, axis=0)` gives the total number of raters who assigned each category.
        *   `p_j = np.sum(testData, axis=0) / (N * n)` calculates the proportion of all assignments to each category.
        *   `np.sum(p_j**2)` is the expected agreement.

    *   `kappa([[2, 1, 1], [1, 2, 1], [1, 1, 2]], 3)`
        *   `total = 12`
        *   `po = (2+2+2)/12 = 0.5`
        *   `row_sums = [4, 4, 4]`, `col_sums = [4, 4, 4]`
        *   `pe = (16+16+16)/144 = 48/144 = 0.3333`
        *   `kappa = (0.5 - 0.3333) / (1 - 0.3333) = 0.1666 / 0.6666 = 0.25`. Correct.

    *   `fleiss_kappa(testData, 10, 5, 14)`
        *   `sum_nij_sq_minus_nij = 688`
        *   `p_bar = 688 / (10 * 14 * 13) = 688 / 1820 = 0.378021978`
        *   `p_j = [20/140, 28/140, 39/140, 21/140, 32/140]`
        *   `pe_bar = (400 + 784 + 1521 + 441 + 1024) / 19600 = 4170 / 19600 = 0.212755102`
        *   `kappa = (0.378021978 - 0.212755102) / (1 - 0.212755102) = 0.165266876 / 0.787244898 = 0.2099307`. Correct.

    *   Import `numpy as np`.
    *   Class `KappaCalculator`.
    *   `@staticmethod` for both methods.
    *   Correct signatures.
    *   Docstrings included.

    *   What if `1 - pe` or `1 - pe_bar` is zero?
        *   The problem doesn't specify how to handle this, but in standard kappa calculations, if there's perfect expected agreement, kappa is often undefined or 1. Given the docstrings and the nature of the problem, we can assume the input will not lead to division by zero.
    *   What if `testData` is passed as a list of lists?
        *   `np.array(testData)` handles this.</thought>```python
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
        testData = np.array(testData)
        total = np.sum(testData)
        
        # Observed agreement (po): sum of diagonal elements / total sum
        po = np.trace(testData) / total
        
        # Expected agreement (pe): sum of (row_sum * col_sum) / total^2
        row_sums = np.sum(testData, axis=1)
        col_sums = np.sum(testData, axis=0)
        pe = np.sum(row_sums * col_sums) / (total**2)
        
        # Cohen's Kappa formula
        kappa_val = (po - pe) / (1 - pe)
        return float(kappa_val)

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
        testData = np.array(testData)
        
        # Observed agreement (P_bar)
        # Formula: [1 / (N * n * (n - 1))] * sum_{i=1}^N sum_{j=1}^k (n_ij^2 - n_ij)
        sum_nij_sq_minus_nij = np.sum(testData**2 - testData)
        p_bar = sum_nij_sq_minus_nij / (N * n * (n - 1))
        
        # Expected agreement (Pe_bar)
        # Formula: sum_{j=1}^k p_j^2 where p_j = (sum_{i=1}^N n_ij) / (N * n)
        p_j = np.sum(testData, axis=0) / (N * n)
        pe_bar = np.sum(p_j**2)
        
        # Fleiss' Kappa formula
        fleiss_kappa_val = (p_bar - pe_bar) / (1 - pe_bar)
        return float(fleiss_kappa_val)

```