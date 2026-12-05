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

        zeros_count = self.binary_string.count('0')
        ones_count = self.binary_string.count('1')

        return {
            'Zeroes': zeros_count / length,
            'Ones': ones_count / length,
            'Bit length': length
        }

    def _binary_to_string(self, encoding):
        """
        Helper method to convert the binary string to a decoded string.
        """
        # Split the binary string into 8-bit chunks and convert each to an integer
        byte_values = [
            int(self.binary_string[i : i + 8], 2)
            for i in range(0, len(self.binary_string), 8)
            if len(self.binary_string[i : i + 8]) == 8
        ]
        return bytes(byte_values).decode(encoding)

    def convert_to_ascii(self):
        """
        Convert the binary string to ascii string.
        >>> bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        >>> bdp.convert_to_ascii()
        'hello'
        """
        return self._binary_to_string('ascii')

    def convert_to_utf8(self):
        """
        Convert the binary string to utf-8 string.
        >>> bdp = BinaryDataProcessor("0110100001100101011011000110110001101111")
        >>> bdp.convert_to_utf8()
        'hello'
        """
        return self._binary_to_string('utf-8')
