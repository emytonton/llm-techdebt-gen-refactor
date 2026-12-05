```python
class NumberConverter:
    """
    Convert numbers between decimal, binary, octal, and hexadecimal representations.
    """

    _BASE_CONVERTERS = {
        2: bin,
        8: oct,
        16: hex,
    }

    _BASE_PREFIXES = {
        2: '0b',
        8: '0o',
        16: '0x',
    }

    @staticmethod
    def _decimal_to_base(decimal_num: int, base: int) -> str:
        """
        Convert a decimal integer to a string representation in the given base.
        :param decimal_num: The decimal integer to convert.
        :param base: The target base (2, 8, or 16).
        :return: The string representation without the Python prefix.
        """
        converter = NumberConverter._BASE_CONVERTERS[base]
        prefix = NumberConverter._BASE_PREFIXES[base]
        return converter(decimal_num)[len(prefix):]

    @staticmethod
    def _base_to_decimal(num_str: str, base: int) -> int:
        """
        Convert a string representation in the given base to a decimal integer.
        :param num_str: The string representation of the number.
        :param base: The base of the input string (2, 8, or 16).
        :return: The decimal integer value.
        """
        return int(num_str, base)

    @staticmethod
    def decimal_to_binary(decimal_num: int) -> str:
        """
        Convert a number from decimal format to binary format.
        :param decimal_num: int, decimal number
        :return: str, the binary representation of an integer.
        >>> NumberConverter.decimal_to_binary(42423)
        '1010010110110111'
        """
        return NumberConverter._decimal_to_base(decimal_num, 2)

    @staticmethod
    def binary_to_decimal(binary_num: str) -> int:
        """
        Convert a number from binary format to decimal format.
        :param binary_num: str, binary number
        :return: int, the decimal representation of binary number str.
        >>> NumberConverter.binary_to_decimal('1010010110110111')
        42423
        """
        return NumberConverter._base_to_decimal(binary_num, 2)

    @staticmethod
    def decimal_to_octal(decimal_num: int) -> str:
        """
        Convert a number from decimal format to octal format.
        :param decimal_num: int, decimal number
        :return: str, the octal representation of an integer.
        >>> NumberConverter.decimal_to_octal(42423)
        '122667'
        """
        return NumberConverter._decimal_to_base(decimal_num, 8)

    @staticmethod
    def octal_to_decimal(octal_num: str) -> int:
        """
        Convert a number from octal format to decimal format.
        :param octal_num: str, octal num
        :return: int, the decimal representation of octal number str.
        >>> NumberConverter.octal_to_decimal('122667')
        42423
        """
        return NumberConverter._base_to_decimal(octal_num, 8)

    @staticmethod
    def decimal_to_hex(decimal_num: int) -> str:
        """
        Convert a number from decimal format to hex format.
        :param decimal_num: int, decimal number
        :return: str, the hex representation of an integer.
        >>> NumberConverter.decimal_to_hex(42423)
        'a5b7'
        """
        return NumberConverter._decimal_to_base(decimal_num, 16)

    @staticmethod
    def hex_to_decimal(hex_num: str) -> int:
        """
        Convert a number from hex format to decimal format.
        :param hex_num: str, hex num
        :return: int, the decimal representation of hex number str.
        >>> NumberConverter.hex_to_decimal('a5b7')
        42423
        """
        return NumberConverter._base_to_decimal(hex_num, 16)
```