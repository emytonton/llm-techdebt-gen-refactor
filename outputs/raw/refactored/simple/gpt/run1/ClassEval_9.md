```python
import operator
from typing import Callable


class BigNumCalculator:
    """
    A calculator for arbitrary-precision integer arithmetic.

    This class provides static methods to perform addition, subtraction,
    and multiplication on large integers represented as strings.
    It leverages Python's built-in arbitrary-precision integer support.
    """

    @staticmethod
    def _calculate(num1: str, num2: str, operation: Callable[[int, int], int]) -> str:
        """
        Core calculation logic shared by all arithmetic operations.

        :param num1: The first operand as a string.
        :param num2: The second operand as a string.
        :param operation: A binary callable (e.g., operator.add) to apply.
        :return: The result of the operation as a string.
        :raises ValueError: If num1 or num2 are not valid integer strings.
        """
        # Python's int type handles arbitrary precision natively.
        # Explicit conversion validates input format implicitly.
        operand1 = int(num1)
        operand2 = int(num2)
        result = operation(operand1, operand2)
        return str(result)

    @staticmethod
    def add(num1: str, num2: str) -> str:
        """
        Adds two big numbers represented as strings.

        :param num1: The first addend.
        :param num2: The second addend.
        :return: The sum as a string.
        :raises ValueError: If inputs are not valid integer strings.

        >>> BigNumCalculator.add("12345678901234567890", "98765432109876543210")
        '111111111011111111100'
        """
        return BigNumCalculator._calculate(num1, num2, operator.add)

    @staticmethod
    def subtract(num1: str, num2: str) -> str:
        """
        Subtracts the second big number from the first.

        :param num1: The minuend.
        :param num2: The subtrahend.
        :return: The difference as a string.
        :raises ValueError: If inputs are not valid integer strings.

        >>> BigNumCalculator.subtract("12345678901234567890", "98765432109876543210")
        '-86419753208641975320'
        """
        return BigNumCalculator._calculate(num1, num2, operator.sub)

    @staticmethod
    def multiply(num1: str, num2: str) -> str:
        """
        Multiplies two big numbers represented as strings.

        :param num1: The first factor.
        :param num2: The second factor.
        :return: The product as a string.
        :raises ValueError: If inputs are not valid integer strings.

        >>> BigNumCalculator.multiply("12345678901234567890", "98765432109876543210")
        '1219326311370217952237463801111263526900'
        """
        return BigNumCalculator._calculate(num1, num2, operator.mul)
```