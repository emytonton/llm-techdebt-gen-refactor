class BinaryDataProcessor:
    """
    This is a class used to process binary data, which includes functions such as 
    clearing non 0 or 1 characters, counting binary string information, and 
    converting to corresponding strings based on different encoding methods.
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
        self.binary_string = "".join(char for char in self.binary_string if char in ('0', '1'))

    def calculate_binary_info(self):
        """
        Calculate the binary string information, including the percentage of 0 and 1, 
        and the total length of the binary string.
        >>> bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        >>> bdp.calculate_binary_info()
        {'Zeroes': 0.475, 'Ones': 0.525, 'Bit length': 40}
        """
        length = len(self.binary_string)
        if length == 0:
            return {'Zeroes': 0.0, 'Ones': 0.0, 'Bit length': 0}

        zeroes_count = self.binary_string.count('0')
        ones_count = self.binary_string.count('1')

        return {
            'Zeroes': zeroes_count / length,
            'Ones': ones_count / length,
            'Bit length': length
        }

    def _get_bytes(self):
        """
        Helper method to convert the binary string into a bytes object by 
        processing it in 8-bit chunks.
        """
        return bytes(
            int(self.binary_string[i : i + 8], 2) 
            for i in range(0, len(self.binary_string), 8)
        )

    def convert_to_ascii(self):
        """
        Convert the binary string to ascii string.
        >>> bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        >>> bdp.convert_to_ascii()
        'hello'
        """
        # 'latin-1' is used to maintain exact behavioral parity with chr(int(byte, 2))
        # for all 8-bit values (0-255).
        return self._get_bytes().decode('latin-1')

    def convert_to_utf8(self):
        """
        Convert the binary string to utf-8 string.
        >>> bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        >>> bdp.convert_to_utf8()
        'hello'
        """
        return self._get_bytes().decode('utf-8')
