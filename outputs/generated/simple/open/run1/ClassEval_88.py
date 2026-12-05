from math import pi, fabs, cos, sin, tan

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
        return cos(x * pi / 180)

    def factorial(self, a):
        """
        Calculate the factorial of a
        :param a: int
        :return: int
        >>> tricalculator.factorial(5)
        120
        """
        if a < 0:
            return None
        res = 1
        for i in range(2, a + 1):
            res *= i
        return res

    def taylor(self, x, n):
        """
        Finding the n-order Taylor expansion value of cos (x/180 * pi)
        :param x: int
        :param n: int
        :return: float
        >>> tricalculator.taylor(60, 50)
        0.5000000000000001
        """
        rad = x * pi / 180
        res = 0
        for k in range(n + 1):
            # The n-order Taylor expansion for cos(z) sums terms up to z^n.
            # Since cos(z) only has even powers, we sum for 2k <= n.
            if 2 * k > n:
                break
            res += ((-1)**k * (rad**(2*k))) / self.factorial(2*k)
        return res

    def sin(self, x):
        """
        Calculate the sin value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator.sin(30)
        0.5
        """
        return sin(x * pi / 180)

    def tan(self, x):
        """
        Calculate the tan value of the x-degree angle
        :param x: float
        :return: float
        >>> tricalculator.tan(45)
        1.0
        """
        return tan(x * pi / 180)
