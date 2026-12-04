```python
from math import pi, fabs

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
        # Using a sufficiently high order for accurate approximation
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
        >>> tricalculator.taylor(60, 50)
        0.5000000000000001
        """
        # Convert degrees to radians and normalize to a manageable range if needed,
        # but standard Taylor expansion works well around [-2pi, 2pi].
        # Here we convert x degrees to radians:
        rad = (x % 360) * (pi / 180.0)
        
        result = 0.0
        for i in range(n):
            coef = (-1) ** i
            num = rad ** (2 * i)
            den = self.factorial(2 * i)
            result += coef * (num / den)
        return result

    def sin(self, x):
        """
        Calculate the sin value of the x-degree angle
        :param x: float
        :return: float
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
        >>> tricalculator.tan(45)
        1.0
        """
        cosine_val = self.cos(x)
        if fabs(cosine_val) < 1e-15:
            raise ValueError("Tangent is undefined for this angle.")
        return self.sin(x) / cosine_val
```