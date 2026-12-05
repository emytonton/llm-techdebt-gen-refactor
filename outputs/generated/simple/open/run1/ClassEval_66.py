import re

class NumericEntityUnescaper:
    """
    This is a class that provides functionality to replace numeric entities with their corresponding characters in a given string.
    """

    def __init__(self):
        pass

    def replace(self, string):
        """
        Replaces numeric character references (HTML entities) in the input string with their corresponding Unicode characters.
        :param string: str, the input string containing numeric character references.
        :return: str, the input string with numeric character references replaced with their corresponding Unicode characters.
        >>> unescaper = NumericEntityUnescaper()
        >>> unescaper.replace("&#65;&#66;&#67;")
        'ABC'

        """
        def decode_entity(match):
            entity = match.group(1)
            # Check if the entity is hexadecimal (starts with 'x' or 'X')
            if entity[0] in 'xX':
                return chr(int(entity[1:], 16))
            # Otherwise, treat it as decimal
            return chr(int(entity, 10))

        # Regex matches &# followed by either (x/X and hex digits) or (decimal digits), ending with ;
        return re.sub(r'&#([xX][0-9a-fA-F]+|[0-9]+);', decode_entity, string)

    @staticmethod
    def is_hex_char(char):
        """
        Determines whether a given character is a hexadecimal digit.
        :param char: str, the character to check.
        :return: bool, True if the character is a hexadecimal digit, False otherwise.
        >>> NumericEntityUnescaper.is_hex_char('a')
        True

        """
        if not char or len(char) != 1:
            return False
        return char.lower() in '0123456789abcdef'
