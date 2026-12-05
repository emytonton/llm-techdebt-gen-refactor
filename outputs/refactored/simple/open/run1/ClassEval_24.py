class ComplexCalculator:
    """
    A utility class that implements basic arithmetic operations for complex numbers.
    """

    @staticmethod
    def add(c1: complex, c2: complex) -> complex:
        """
        Adds two complex numbers.
        :param c1: The first complex number.
        :param c2: The second complex number.
        :return: The sum of the two complex numbers.
        >>> complexCalculator = ComplexCalculator()
        >>> complexCalculator.add(1+2j, 3+4j)
        (4+6j)
        """
        return c1 + c2

    @staticmethod
    def subtract(c1: complex, c2: complex) -> complex:
        """
        Subtracts two complex numbers.
        :param c1: The first complex number.
        :param c2: The second complex number.
        :return: The difference of the two complex numbers.
        >>> complexCalculator = ComplexCalculator()
        >>> complexCalculator.subtract(1+2j, 3+4j)
        (-2-2j)
        """
        return c1 - c2

    @staticmethod
    def multiply(c1: complex, c2: complex) -> complex:
        """
        Multiplies two complex numbers.
        :param c1: The first complex number.
        :param c2: The second complex number.
        :return: The product of the two complex numbers.
        >>> complexCalculator = ComplexCalculator()
        >>> complexCalculator.multiply(1+2j, 3+4j)
        (-5+10j)
        """
        return c1 * c2

    @staticmethod
    def divide(c1: complex, c2: complex) -> complex:
        """
        Divides two complex numbers.
        :param c1: The first complex number.
        :param c2: The second complex number.
        :return: The quotient of the two complex numbers.
        >>> complexCalculator = ComplexCalculator()
        >>> complexCalculator.divide(1+2j, 3+4j)
        (0.44+0.08j)
        """
        return c1 / c2
