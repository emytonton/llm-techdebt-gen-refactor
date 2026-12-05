```python
import socket
import netifaces
from typing import Tuple


class IpUtil:
    """
    Utility class for IP address operations including validation and hostname resolution.
    """

    @staticmethod
    def _is_valid_ip(ip_address: str, family: int) -> bool:
        """
        Check if the given IP address is valid for the specified address family.

        :param ip_address: The IP address string to validate.
        :param family: Address family constant (socket.AF_INET or socket.AF_INET6).
        :return: True if valid, False otherwise.
        """
        try:
            socket.inet_pton(family, ip_address)
            return True
        except OSError:  # socket.error is an alias for OSError in Python 3
            return False

    @staticmethod
    def is_valid_ipv4(ip_address: str) -> bool:
        """
        Check if the given IP address is a valid IPv4 address.

        :param ip_address: The IP address to check.
        :return: True if the IP address is valid, False otherwise.
        >>> IpUtil.is_valid_ipv4('192.168.0.123')
        True
        >>> IpUtil.is_valid_ipv4('256.0.0.0')
        False
        """
        return IpUtil._is_valid_ip(ip_address, socket.AF_INET)

    @staticmethod
    def is_valid_ipv6(ip_address: str) -> bool:
        """
        Check if the given IP address is a valid IPv6 address.

        :param ip_address: The IP address to check.
        :return: True if the IP address is valid, False otherwise.
        >>> IpUtil.is_valid_ipv6('2001:0db8:85a3:0000:0000:8a2e:0370:7334')
        True
        >>> IpUtil.is_valid_ipv6('2001:0db8:85a3:::8a2e:0370:7334')
        False
        """
        return IpUtil._is_valid_ip(ip_address, socket.AF_INET6)

    @staticmethod
    def get_hostname(ip_address: str) -> str:
        """
        Get the hostname associated with the given IP address.

        :param ip_address: The IP address to get the hostname for.
        :return: The hostname associated with the IP address, or an empty string if not found.
        >>> IpUtil.get_hostname('110.242.68.3')
        'www.baidu.com'
        >>> IpUtil.get_hostname('10.0.0.1')
        ''
        """
        try:
            hostname, _, _ = socket.gethostbyaddr(ip_address)
            return hostname
        except socket.herror:
            return ""
```