```python
class IPAddress:
    """
    This is a class to process IP Address, including validating, getting the octets and obtaining the binary representation of a valid IP address.
    """

    def __init__(self, ip_address):
        """
        Initialize the IP address to the specified address
        :param ip_address:string
        """
        self.ip_address = ip_address

    def _get_octets_if_valid(self):
        """
        Helper method to validate the IP address and return the octets as strings if valid.
        :return: list of strings if valid, None otherwise
        """
        parts = self.ip_address.split('.')
        if len(parts) != 4:
            return None
        for part in parts:
            if not part.isdigit():
                return None
            num = int(part)
            if num < 0 or num > 255:
                return None
        return parts

    def is_valid(self):
        """
        Judge whether the IP address is valid, that is, whether the IP address is composed of four Decimal digits separated by '.'. Each digit is greater than or equal to 0 and less than or equal to 255
        :return: bool
        >>> ipaddress = IPAddress("10.10.10.10")
        >>> ipaddress.is_valid()
        True
        """
        return self._get_octets_if_valid() is not None

    def get_octets(self):
        """
        If the IP address is valid, the list of four decimal numbers separated by "." constituting the IP address is returned; otherwise, an empty list is returned
        :return: list
        >>> ipaddress = IPAddress("10.10.10.10")
        >>> ipaddress.get_octets()
        ["10", "10", "10", "10"]
        """
        octets = self._get_octets_if_valid()
        return octets if octets is not None else []

    def get_binary(self):
        """
        If the IP address is valid, return the binary form of the IP address; otherwise, return ''
        :return: string
        >>> ipaddress = IPAddress("10.10.10.10")
        >>> ipaddress.get_binary()
        "00001010.00001010.00001010.00001010"
        """
        octets = self._get_octets_if_valid()
        if octets is None:
            return ''
        binary_octets = [format(int(octet), '08b') for octet in octets]
        return '.'.join(binary_octets)
```