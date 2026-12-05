```python
class IPAddress:
    """
    This is a class to process IP Address, including validating, getting the octets and obtaining the binary representation of a valid IP address.
    """

    def __init__(self, ip_address):
        """
        Initialize the IP address to the specified address
        :param ip_address: string
        """
        self.ip_address = ip_address
        self._octets = None  # Cached list of string octets if valid
        self._valid = None   # Cached validation result

    def _validate(self):
        """
        Validate the IP address and cache the octets if valid.
        :return: bool
        """
        if self._valid is not None:
            return self._valid

        parts = self.ip_address.split('.')
        if len(parts) != 4:
            self._valid = False
            return False

        for part in parts:
            if not part.isdigit():
                self._valid = False
                return False
            num = int(part)
            if num < 0 or num > 255:
                self._valid = False
                return False

        self._octets = parts
        self._valid = True
        return True

    def is_valid(self):
        """
        Judge whether the IP address is valid, that is, whether the IP address is composed of four Decimal digits separated by '.'. Each digit is greater than or equal to 0 and less than or equal to 255
        :return: bool
        >>> ipaddress = IPAddress("10.10.10.10")
        >>> ipaddress.is_valid()
        True
        """
        return self._validate()

    def get_octets(self):
        """
        If the IP address is valid, the list of four decimal numbers separated by "." constituting the IP address is returned; otherwise, an empty list is returned
        :return: list
        >>> ipaddress = IPAddress("10.10.10.10")
        >>> ipaddress.get_octets()
        ["10", "10", "10", "10"]
        """
        if not self._validate():
            return []
        return self._octets

    def get_binary(self):
        """
        If the IP address is valid, return the binary form of the IP address; otherwise, return ''
        :return: string
        >>> ipaddress = IPAddress("10.10.10.10")
        >>> ipaddress.get_binary()
        "00001010.00001010.00001010.00001010"
        """
        if not self._validate():
            return ''
        binary_octets = [format(int(octet), '08b') for octet in self._octets]
        return '.'.join(binary_octets)
```