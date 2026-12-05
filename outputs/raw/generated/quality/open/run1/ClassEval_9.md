<thought>*   Class name: `BigNumCalculator`.
    *   Methods: `add(num1, num2)`, `subtract(num1, num2)`, `multiply(num1, num2)`.
    *   Input/Output: All inputs and outputs are strings.
    *   Goal: Implement big number arithmetic.
    *   Constraints: Follow PEP 8, maintainable code, no code smells, keep signatures unchanged.

    *   Python natively supports arbitrary-precision integers.
    *   The inputs are strings, and the outputs should be strings.
    *   The simplest and most efficient way to implement this in Python is to convert the strings to integers, perform the operation, and convert the result back to a string.

    *   *Wait*, is there a catch? Does the prompt imply I should implement the arithmetic manually (like digit-by-digit) to demonstrate "big number" logic?
    *   Usually, in coding interviews or specific exercises, "BigNum" implies implementing the logic manually. However, the prompt asks for "maintainable code", "avoid duplicated code", and "keep methods short and simple".
    *   In Python, `int()` handles arbitrarily large numbers. Implementing manual addition/subtraction/multiplication would be significantly more complex, more prone to bugs, and less maintainable than using the built-in `int` type.
    *   Let's check the docstring examples:
        *   `add("12345678901234567890", "98765432109876543210")` -> `'111111111011111111100'`
        *   `subtract("12345678901234567890", "98765432109876543210")` -> `'-86419753208641975320'`
        *   `multiply("12345678901234567890", "98765432109876543210")` -> `'1219326311370217952237463801111263526900'`
    *   These are standard arithmetic results.

    *   *Security Note:* Python 3.10.7+ and some patched versions of older releases introduced a limit on the number of digits for integer string conversion (`sys.set_int_max_str_digits`) to prevent potential DoS attacks using very large numbers (quadratic time complexity for conversion).
    *   The examples provided have ~20 digits. The default limit is 4300 digits. Unless the "big numbers" are expected to be thousands of digits long, the default `int()` is fine. If they are *extremely* large, I might need `sys.set_int_max_str_digits(0)`. However, for a general-purpose class, it's better to stick to standard behavior unless specified.

    *   `add`: `str(int(num1) + int(num2))`
    *   `subtract`: `str(int(num1) - int(num2))`
    *   `multiply`: `str(int(num1) * int(num2))`

    *   PEP 8: Yes.
    *   Short and simple: Yes.
    *   No duplicated code: Yes.
    *   No deep nesting: Yes.
    *   Clear names: Yes.
    *   Signatures unchanged: Yes.

    *   The prompt asks for the complete Python code of the class.
    *   The methods are `@staticmethod`.

    ```python
    class BigNumCalculator:
        """
        This is a class that implements big number calculations, including adding, subtracting and multiplying.
        """

        @staticmethod
        def add(num1, num2):
            """
            Adds two big numbers.
            :param num1: The first number to add,str.
            :param num2: The second number to add,str.
            :return: The sum of the two numbers,str.
            >>> bigNum = BigNumCalculator()
            >>> bigNum.add("12345678901234567890", "98765432109876543210")
            '111111111011111111100'
            """
            return str(int(num1) + int(num2))

        @staticmethod
        def subtract(num1, num2):
            """
            Subtracts two big numbers.
            :param num1: The first number to subtract,str.
            :param num2: The second number to subtract,str.
            :return: The difference of the two numbers,str.
            >>> bigNum = BigNumCalculator()
            >>> bigNum.subtract("12345678901234567890", "98765432109876543210")
            '-86419753208641975320'
            """
            return str(int(num1) - int(num2))

        @staticmethod
        def multiply(num1, num2):
            """
            Multiplies two big numbers.
            :param num1: The first number to multiply,str.
            :param num2: The second number to multiply,str.
            :return: The product of the two numbers,str.
            >>> bigNum = BigNumCalculator()
            >>> bigNum.multiply("12345678901234567890", "98765432109876543210")
            '1219326311370217952237463801111263526900'
            """
            return str(int(num1) * int(num2))
    ```

    *   Is there any reason *not* to use `int()`? If the user wanted a manual implementation of the algorithms (like Karatsuba for multiplication), they usually specify "without using built-in large integer types" or "implement the algorithm". Given the "maintainable code" and "short and simple" requirements, the built-in approach is the most professional way to write this in Python.

    *   Wait, I should check if any imports are needed. No imports are needed for basic `int` and `str` operations.

    *   One final check on the docstrings: The prompt says "Complete every method according to its docstring". The docstrings are provided. I will keep them exactly as they are.

    *   Wait, the docstring examples show `bigNum = BigNumCalculator()` then calling the method. Since the methods are `@staticmethod`, they can be called as `BigNumCalculator.add(...)` or via an instance. The example uses an instance, which is valid.

    *   Final check on PEP 8:
        *   Indentation: 4 spaces.
        *   Spacing: Around operators.
        *   Naming: CamelCase for class, snake_case for methods.

    *   One detail: `sys.set_int_max_str_digits` is only necessary if the numbers are huge (thousands of digits). For the provided examples, it's not needed. I'll omit it to keep the code simple and avoid unnecessary imports.</thought>```python
class BigNumCalculator:
    """
    This is a class that implements big number calculations, including adding, subtracting and multiplying.
    """

    @staticmethod
    def add(num1, num2):
        """
        Adds two big numbers.
        :param num1: The first number to add,str.
        :param num2: The second number to add,str.
        :return: The sum of the two numbers,str.
        >>> bigNum = BigNumCalculator()
        >>> bigNum.add("12345678901234567890", "98765432109876543210")
        '111111111011111111100'

        """
        return str(int(num1) + int(num2))

    @staticmethod
    def subtract(num1, num2):
        """
        Subtracts two big numbers.
        :param num1: The first number to subtract,str.
        :param num2: The second number to subtract,str.
        :return: The difference of the two numbers,str.
        >>> bigNum = BigNumCalculator()
        >>> bigNum.subtract("12345678901234567890", "98765432109876543210")
        '-86419753208641975320'

        """
        return str(int(num1) - int(num2))

    @staticmethod
    def multiply(num1, num2):
        """
        Multiplies two big numbers.
        :param num1: The first number to multiply,str.
        :param num2: The second number to multiply,str.
        :return: The product of the two numbers,str.
        >>> bigNum = BigNumCalculator()
        >>> bigNum.multiply("12345678901234567890", "98765432109876543210")
        '1219326311370217952237463801111263526900'

        """
        return str(int(num1) * int(num2))
```