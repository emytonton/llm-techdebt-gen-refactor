<thought>*   Class name: `NumberConverter`
    *   Methods:
        *   `decimal_to_binary(decimal_num)`: int -> str (binary)
        *   `binary_to_decimal(binary_num)`: str (binary) -> int
        *   `decimal_to_octal(decimal_num)`: int -> str (octal)
        *   `octal_to_decimal(octal_num)`: str (octal) -> int
        *   `decimal_to_hex(decimal_num)`: int -> str (hex)
        *   `hex_to_decimal(hex_num)`: str (hex) -> int
    *   Constraints: Keep class name, method names, and signatures unchanged. Return only the complete Python code in a single block.

    *   `decimal_to_binary`: Use `bin(decimal_num)`. `bin()` returns a string starting with '0b'. Need to slice it: `bin(decimal_num)[2:]`.
    *   `binary_to_decimal`: Use `int(binary_num, 2)`.
    *   `decimal_to_octal`: Use `oct(decimal_num)`. `oct()` returns a string starting with '0o'. Need to slice it: `oct(decimal_num)[2:]`.
    *   `octal_to_decimal`: Use `int(octal_num, 8)`.
    *   `decimal_to_hex`: Use `hex(decimal_num)`. `hex()` returns a string starting with '0x'. Need to slice it: `hex(decimal_num)[2:]`.
    *   `hex_to_decimal`: Use `int(hex_num, 16)`.

    *   `decimal_to_binary(42423)` -> `bin(42423)` is `'0b1010010110110111'`, slice `[2:]` is `'1010010110110111'`. Correct.
    *   `binary_to_decimal('1010010110110111')` -> `int('1010010110110111', 2)` is `42423`. Correct.
    *   `decimal_to_octal(42423)` -> `oct(42423)` is `'0o122667'`, slice `[2:]` is `'122667'`. Correct.
    *   `octal_to_decimal('122667')` -> `int('122667', 8)` is `42423`. Correct.
    *   `decimal_to_hex(42423)` -> `hex(42423)` is `'0xa5b7'`, slice `[2:]` is `'a5b7'`. Correct.
    *   `hex_to_decimal('a5b7')` -> `int('a5b7', 16)` is `42423`. Correct.

    *   Ensure all docstrings are preserved.
    *   Ensure `@staticmethod` decorators are present.
    *   Ensure signatures are exactly as requested.</thought>```python
class NumberConverter:
    """
    The class allows to convert  decimal to binary, octal and hexadecimal repectively and contrarily
    """

    @staticmethod
    def decimal_to_binary(decimal_num):
        """
        Convert a number from decimal format to binary format.
        :param decimal_num: int, decimal number
        :return: str, the binary representation of an integer.
        >>> NumberConverter.decimal_to_binary(42423)
        '1010010110110111'
        """
        return bin(decimal_num)[2:]

    @staticmethod
    def binary_to_decimal(binary_num):
        """
        Convert a number from binary format to decimal format.
        :param binary_num: str, binary number
        :return: int, the decimal representation of binary number str.
        >>> NumberConverter.binary_to_decimal('1010010110110111')
        42423
        """
        return int(binary_num, 2)

    @staticmethod
    def decimal_to_octal(decimal_num):
        """
        Convert a number from decimal format to octal format.
        :param decimal_num: int, decimal number
        :return: str, the octal representation of an integer.
        >>> NumberConverter.decimal_to_octal(42423)
        '122667'
        """
        return oct(decimal_num)[2:]

    @staticmethod
    def octal_to_decimal(octal_num):
        """
        Convert a number from octal format to decimal format.
        :param octal_num: str, octal num
        :return: int, the decimal representation of octal number str.
        >>> NumberConverter.octal_to_decimal('122667')
        42423
        """
        return int(octal_num, 8)

    @staticmethod
    def decimal_to_hex(decimal_num):
        """
        Convert a number from decimal format to hex format.
        :param decimal_num: int, decimal number
        :return hex_num: str, the hex representation of an integer.
        >>> NumberConverter.decimal_to_hex(42423)
        'a5b7'
        """
        return hex(decimal_num)[2:]

    @staticmethod
    def hex_to_decimal(hex_num):
        """
        Convert a number from hex format to decimal format.
        :param hex_num: str, hex num
        :return: int, the decimal representation of hex number str.
        >>> NumberConverter.hex_to_decimal('a5b7')
        42423
        """
        return int(hex_num, 16)
```