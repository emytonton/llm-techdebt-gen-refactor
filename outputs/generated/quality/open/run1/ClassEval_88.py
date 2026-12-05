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
        z = x * pi / 180
        result = 0.0
        # The n-th order Taylor polynomial for cos(z) sums terms up to z^n.
        # Since cos(z) only has even powers, we sum k from 0 to n // 2.
        for k in range(n // 2 + 1):
            term = ((-1)**k * (z**(2 * k))) / self.factorial(2 * k)
            result += term
        return result

    def cos(self, x):
        """
        Calculate the cos value of the x-degree angle
        :param x:float
        :return:float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.cos(60)
        0.5
        """
        # Use a high order (e.g., 100) to ensure high precision for the result.
        return self.taylor(x, 100)

    def sin(self, x):
        """
        Calculate the sin value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.sin(30)
        0.5
        """
        z = x * pi / 180
        result = 0.0
        # Taylor series for sin(z) = sum_{k=0}^inf (-1)^k * z^(2k+1) / (2k+1)!
        # Using 100 terms for high precision.
        for k in range(100):
            term = ((-1)**k * (z**(2 * k + 1))) / self.factorial(2 * k + 1)
            result += term
        return result

    def tan(self, x):
        """
        Calculate the tan value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.tan(45)
        1.0
        """
        # tan(x) = sin(x) / cos(x)
        return self.sin(x) / self.cos(x)
