```python
class BinaryDataProcessor:
    """
    This is a class used to process binary data, which includes functions such as clearing non 0 or 1 characters, counting binary string information, and converting to corresponding strings based on different encoding methods.
    """

    def __init__(self, binary_string):
        """
        Initialize the class with a binary string and clean it by removing all non 0 or 1 characters.
        """
        self.binary_string = binary_string
        self.clean_non_binary_chars()

    def clean_non_binary_chars(self):
        """
        Clean the binary string by removing all non 0 or 1 characters.
        >>> bdp = BinaryDataProcessor("01101000daf3e4r01100101011011000110110001101111")
        >>> bdp.clean_non_binary_chars()
        >>> bdp.binary_string
        '0110100001100101011011000110110001101111'
        """
        self.binary_string = ''.join(ch for ch in self.binary_string if ch in '01')

    def calculate_binary_info(self):
        """
        Calculate the binary string information, including the percentage of 0 and 1, and the total length of the binary string.
        >>> bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        >>> bdp.calculate_binary_info()
        {'Zeroes': 0.475, 'Ones': 0.525, 'Bit length': 40}
        """
        total = len(self.binary_string)
        if total == 0:
            return {'Zeroes': 0.0, 'Ones': 0.0, 'Bit length': 0}
        zero_count = self.binary_string.count('0')
        one_count = total - zero_count
        return {
            'Zeroes': round(zero_count / total, 3),
            'Ones': round(one_count / total, 3),
            'Bit length': total
        }

    def _binary_to_bytes(self):
        """Convert the cleaned binary string to a bytes object."""
        # Ensure the binary string length is a multiple of 8
        if len(self.binary_string) % 8 != 0:
            raise ValueError("Binary string length must be a multiple of 8 for conversion.")
        byte_values = [
            int(self.binary_string[i:i+8], 2)
            for i in range(0, len(self.binary_string), 8)
        ]
        return bytes(byte_values)

    def convert_to_ascii(self):
        """
        Convert the binary string to ascii string.
        >>> bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        >>> bdp.convert_to_ascii()
        'hello'
        """
        return self._binary_to_bytes().decode('ascii')

    def convert_to_utf8(self):
        """
        Convert the binary string to utf-8 string.
        >>> bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        >>> bdp.convert_to_utf8()
        'hello'
        """
        return self._binary_to_bytes().decode('utf-8')
```