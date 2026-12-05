from math import pi, cos, sin, tan, factorial

class TriCalculator:
    """
    The class allows to calculate trigonometric values, including cosine, sine, and tangent, 
    using Taylor series approximations.
    """

    def _deg_to_rad(self, x):
        """Helper method to convert degrees to radians."""
        return x * pi / 180

    def cos(self, x):
        """
        Calculate the cos value of the x-degree angle
        :param x:float
        :return:float
        >>> tricalculator = TriCalculator()
        >>> tricalculator.cos(60)
        0.5
        """
        return cos(self._deg_to_rad(x))

    def factorial(self, a):
        """
        Calculate the factorial of a
        :param a: int
        :return: int
        >>> tricalculator.factorial(5)
        120
        """
        return factorial(a) if a >= 0 else None

    def taylor(self, x, n):
        """
        Finding the n-order Taylor expansion value of cos (x/180 * pi)
        :param x: int
        :param n: int
        :return: float
        >>> tricalculator.taylor(60, 50)
        0.5000000000000001
        """
        rad = self._deg_to_rad(x)
        # The n-order Taylor expansion for cos(z) sums terms up to z^n.
        # Since cos(z) only has even powers, we sum for 2k <= n.
        return sum(((-1)**k * (rad**(2*k))) / self.factorial(2*k) 
                   for k in range((n // 2) + 1))

    def sin(self, x):
        """
        Calculate the sin value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator.sin(30)
        0.5
        """
        return sin(self._deg_to_rad(x))

    def tan(self, x):
        """
        Calculate the tan value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator.tan(45)
        1.0
        """
        return tan(self._deg_to_rad(x))
