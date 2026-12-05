```python
from numbers import Complex
from typing import Union


class ComplexCalculator:
    """
    A calculator for performing basic arithmetic operations on complex numbers.

    All methods are stateless and can be called without instantiating the class.
    Supports any numeric types that implement the complex number protocol
    (e.g., `complex`, `int`, `float`).
    """

    @staticmethod
    def add(c1: Union[Complex, float, int], c2: Union[Complex, float, int]) -> complex:
        """
        Return the sum of two complex numbers.

        Args:
            c1: The first addend.
            c2: The second addend.

        Returns:
            The complex sum of `c1` and `c2`.

        Examples:
            >>> ComplexCalculator.add(1+2j, 3+4j)
            (4+6j)
            >>> ComplexCalculator.add(5, 2j)
            (5+2j)
        """
        return c1 + c2

    @staticmethod
    def subtract(c1: Union[Complex, float, int], c2: Union[Complex, float, int]) -> complex:
        """
        Return the difference of two complex numbers.

        Args:
            c1: The minuend.
            c2: The subtrahend.

        Returns:
            The complex difference `c1 - c2`.

        Examples:
            >>> ComplexCalculator.subtract(1+2j, 3+4j)
            (-2-2j)
            >>> ComplexCalculator.subtract(5, 2j)
            (5-2j)
        """
        return c1 - c2

    @staticmethod
    def multiply(c1: Union[Complex, float, int], c2: Union[Complex, float, int]) -> complex:
        """
        Return the product of two complex numbers.

        Args:
            c1: The first factor.
            c2: The second factor.

        Returns:
            The complex product of `c1` and `c2`.

        Examples:
            >>> ComplexCalculator.multiply(1+2j, 3+4j)
            (-5+10j)
            >>> ComplexCalculator.multiply(2, 3+4j)
            (6+8j)
        """
        return c1 * c2

    @staticmethod
    def divide(c1: Union[Complex, float, int], c2: Union[Complex, float, int]) -> complex:
        """
        Return the quotient of two complex numbers.

        Args:
            c1: The dividend.
            c2: The divisor.

        Returns:
            The complex quotient `c1 / c2`.

        Raises:
            ZeroDivisionError: If `c2` is zero.

        Examples:
            >>> ComplexCalculator.divide(1+2j, 3+4j)
            (0.44+0.08j)
            >>> ComplexCalculator.divide(10, 2)
            (5+0j)
        """
        return c1 / c2
```