```python
import re

class NumericEntityUnescaper:
    """
    Provides functionality to replace numeric character references (HTML entities)
    with their corresponding Unicode characters.
    """

    # Pre-compiled regex pattern for performance
    _ENTITY_PATTERN = re.compile(r'&#(?:x([0-9a-fA-F]+)|(\d+));')

    def replace(self, string: str) -> str:
        """
        Replaces numeric character references in the input string with their
        corresponding Unicode characters.

        :param string: Input string containing numeric character references.
        :return: String with numeric character references replaced.
        >>> unescaper = NumericEntityUnescaper()
        >>> unescaper.replace("&#65;&#66;&#67;")
        'ABC'
        """
        return self._ENTITY_PATTERN.sub(self._replace_entity, string)

    @staticmethod
    def _replace_entity(match: re.Match) -> str:
        """
        Replaces a single matched numeric entity with its Unicode character.

        :param match: Regex match object containing the entity.
        :return: Corresponding Unicode character or original entity if invalid.
        """
        hex_part, dec_part = match.group(1), match.group(2)
        try:
            code_point = int(hex_part, 16) if hex_part is not None else int(dec_part, 10)
            return chr(code_point)
        except (ValueError, OverflowError):
            return match.group(0)

    @staticmethod
    def is_hex_char(char: str) -> bool:
        """
        Determines whether a given character is a hexadecimal digit.

        :param char: Character to check.
        :return: True if the character is a hexadecimal digit, False otherwise.
        >>> NumericEntityUnescaper.is_hex_char('a')
        True
        """
        return len(char) == 1 and char in "0123456789abcdefABCDEF"
```