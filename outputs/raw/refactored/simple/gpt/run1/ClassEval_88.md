```python
from math import pi

class TriCalculator:
    """
    The class allows to calculate trigonometric values, including cosine, sine, and tangent,
    using Taylor series approximations.
    """

    def __init__(self):
        # Cache for factorial results to avoid redundant calculations
        self._factorial_cache = {0: 1, 1: 1}

    def cos(self, x):
        """
        Calculate the cos value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.cos(60)
        0.5
        """
        # Use 50 terms for the Taylor expansion as demonstrated in the example
        return self.taylor(x, 50)

    def factorial(self, a):
        """
        Calculate the factorial of a
        :param a: int
        :return: int
        >>> tricalculator = TriCalculator()
        >>> tricalculator.factorial(5)
        120
        """
        if a < 0:
            raise ValueError("Factorial not defined for negative numbers")
        if a in self._factorial_cache:
            return self._factorial_cache[a]

        # Compute iteratively from the largest cached value
        # Find the largest cached key less than a
        max_cached = max(k for k in self._factorial_cache if k <= a)
        result = self._factorial_cache[max_cached]
        for i in range(max_cached + 1, a + 1):
            result *= i
            self._factorial_cache[i] = result
        return result

    def taylor(self, x, n):
        """
        Finding the n-order Taylor expansion value of cos (x/180 * pi)
        :param x: int
        :param n: int
        :return: float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.taylor(60, 50)
        0.5000000000000001
        """
        # Reduce angle to the range [-180, 180] for better convergence
        x = x % 360
        if x > 180:
            x -= 360
        x_rad = x * pi / 180
        total = 0.0
        for k in range(n):
            term = ((-1) ** k) * (x_rad ** (2 * k)) / self.factorial(2 * k)
            total += term
        return total

    def sin(self, x):
        """
        Calculate the sin value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.sin(30)
        0.5
        """
        # sin(x) = cos(90 - x)
        return self.cos(90 - x)

    def tan(self, x):
        """
        Calculate the tan value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.tan(45)
        1.0
        """
        return self.sin(x) / self.cos(x)
```