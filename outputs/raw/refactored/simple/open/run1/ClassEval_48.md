<thought>*   Class: `IpUtil`
    *   Methods:
        *   `is_valid_ipv4(ip_address)`: Uses `socket.inet_pton(socket.AF_INET, ip_address)`.
        *   `is_valid_ipv6(ip_address)`: Uses `socket.inet_pton(socket.AF_INET6, ip_address)`.
        *   `get_hostname(ip_address)`: Uses `socket.gethostbyaddr(ip_address)[0]`.
    *   Imports: `socket`, `netifaces` (Note: `netifaces` is imported but never used).

    *   *Unused Import:* `netifaces` is imported but not used anywhere in the class.
    *   *Code Duplication:* `is_valid_ipv4` and `is_valid_ipv6` are almost identical, differing only by the address family constant (`socket.AF_INET` vs `socket.AF_INET6`).
    *   *Complexity:* Low, but the duplication can be abstracted.
    *   *Readability:* Generally okay, but docstrings could be cleaner.

    *   Remove `import netifaces`.
    *   Create a private helper method `_is_valid_ip(ip_address, family)` to handle the `try-except` logic for both IPv4 and IPv6.
    *   Keep the public API exactly as requested.

    *   `is_valid_ipv4(ip_address)` -> calls `_is_valid_ip(ip_address, socket.AF_INET)`.
    *   `is_valid_ipv6(ip_address)` -> calls `_is_valid_ip(ip_address, socket.AF_INET6)`.
    *   `get_hostname(ip_address)` -> remains largely the same, but ensure it's clean.

    *   Class name: `IpUtil` (Check)
    *   Public method names: `is_valid_ipv4`, `is_valid_ipv6`, `get_hostname` (Check)
    *   Signatures: `(ip_address)` (Check)
    *   Return values: `bool`, `bool`, `string` (Check)

    *   `socket.inet_pton` is the standard way to validate IP addresses in Python.
    *   `socket.gethostbyaddr` is the standard way to get a hostname.

    *   Remove `netifaces`.
    *   Implement `_is_valid_ip`.
    *   Update public methods.</thought>```python
import socket


class IpUtil:
    """
    A utility class for IP address operations, providing functionality to validate 
    IPv4 and IPv6 addresses and retrieve hostnames.
    """

    @staticmethod
    def is_valid_ipv4(ip_address):
        """
        Check if the given IP address is a valid IPv4 address.
        :param ip_address: string, the IP address to check
        :return: bool, True if the IP address is valid, False otherwise
        >>> IpUtil.is_valid_ipv4('192.168.0.123')
        True
        >>> IpUtil.is_valid_ipv4('256.0.0.0')
        False
        """
        return IpUtil._is_valid_ip(ip_address, socket.AF_INET)

    @staticmethod
    def is_valid_ipv6(ip_address):
        """
        Check if the given IP address is a valid IPv6 address.
        :param ip_address: string, the IP address to check
        :return: bool, True if the IP address is valid, False otherwise
        >>> IpUtil.is_valid_ipv6('2001:0db8:85a3:0000:0000:8a2e:0370:7334')
        True
        >>> IpUtil.is_valid_ipv6('2001:0db8:85a3:::8a2e:0370:7334')
        False
        """
        return IpUtil._is_valid_ip(ip_address, socket.AF_INET6)

    @staticmethod
    def get_hostname(ip_address):
        """
        Get the hostname associated with the given IP address.
        :param ip_address: string, the IP address to get the hostname for
        :return: string, the hostname associated with the IP address
        >>> IpUtil.get_hostname('110.242.68.3')
        'www.baidu.com'
        >>> IpUtil.get_hostname('10.0.0.1')
        ''
        """
        try:
            return socket.gethostbyaddr(ip_address)[0]
        except (socket.herror, socket.gaierror):
            return ""

    @staticmethod
    def _is_valid_ip(ip_address, family):
        """
        Helper method to validate an IP address based on the address family.
        """
        try:
            socket.inet_pton(family, ip_address)
            return True
        except (socket.error, TypeError):
            return False
```