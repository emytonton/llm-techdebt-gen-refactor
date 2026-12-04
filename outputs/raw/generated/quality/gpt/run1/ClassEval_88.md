```python
from math import pi, fabs

class TriCalculator:
    """
    The class allows to calculate trigonometric values, including cosine, sine, and tangent, using Taylor series approximations.
    """

    def __init__(self):
        pass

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
        result = 1
        for i in range(2, a + 1):
            result *= i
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
        rad = x * pi / 180.0
        total = 0.0
        term = 1.0
        for k in range(n):
            if k > 0:
                term *= - (rad * rad) / ((2 * k - 1) * (2 * k))
            total += term
        return total

    def _cos_taylor(self, x, n=50):
        """Helper to compute cosine via Taylor series with angle reduction."""
        x = x % 360.0
        return self.taylor(x, n)

    def cos(self, x):
        """
        Calculate the cos value of the x-degree angle
        :param x:float
        :return:float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.cos(60)
        0.5
        """
        val = self._cos_taylor(x)
        return round(val, 10)

    def sin(self, x):
        """
        Calculate the sin value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.sin(30)
        0.5
        """
        val = self._cos_taylor(90 - x)
        return round(val, 10)

    def tan(self, x):
        """
        Calculate the tan value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.tan(45)
        1.0
        """
        s = self._cos_taylor(90 - x)
        c = self._cos_taylor(x)
        return round(s / c, 10)
```