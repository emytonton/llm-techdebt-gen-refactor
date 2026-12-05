```python
from math import pi
import math

class TriCalculator:
    """
    The class allows to calculate trigonometric values, including cosine, sine, and tangent, using Taylor series approximations.
    """

    def __init__(self):
        pass

    def cos(self, x):
        """
        Calculate the cos value of the x-degree angle
        :param x:float
        :return:float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.cos(60)
        0.5
        """
        return self.taylor(x, 50)

    def factorial(self, a):
        """
        Calculate the factorial of a
        :param a: int
        :return: int
        >>> tricalculator.factorial(5)
        120
        """
        if a < 0:
            raise ValueError("Factorial is not defined for negative numbers.")
        return math.factorial(a)

    def taylor(self, x, n):
        """
        Finding the n-order Taylor expansion value of cos (x/180 * pi)
        :param x: int
        :param n: int
        :return: float
        >>> tricalculator.taylor(60, 50)
        0.5000000000000001
        """
        # Convert degrees to radians and normalize into a manageable range
        rad = (x % 360) * (pi / 180.0)
        
        # Taylor series for cos(rad) = sum_{k=0}^{n} ((-1)^k * rad^(2k)) / (2k)!
        total_sum = 0.0
        term = 1.0
        
        for k in range(n):
            if k > 0:
                # Compute next term incrementally to avoid redundant powers and factorials
                term *= -1.0 * rad * rad / ((2 * k) * (2 * k - 1))
            total_sum += term
            
        return total_sum

    def sin(self, x):
        """
        Calculate the sin value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator.sin(30)
        0.5
        """
        # sin(x) = cos(90 - x)
        return self.cos(90.0 - x)

    def tan(self, x):
        """
        Calculate the tan value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator.tan(45)
        1.0
        """
        s = self.sin(x)
        c = self.cos(x)
        if c == 0:
            raise ZeroDivisionError("Tangent is undefined for this angle.")
        return s / c
```