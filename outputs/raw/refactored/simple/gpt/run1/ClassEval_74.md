```python
from typing import Any, Dict, List, Optional, Union


class Server:
    """
    A server class that manages a whitelist of addresses and handles
    sending/receiving of messages.
    """

    def __init__(self) -> None:
        """
        Initialize the whitelist as an empty list, and initialize the sending
        and receiving information as empty dictionaries.
        """
        self._white_list: List[int] = []
        self._send_struct: Dict[str, Any] = {}
        self._receive_struct: Dict[str, Any] = {}

    def add_white_list(self, addr: int) -> Union[List[int], bool]:
        """
        Add an address to the whitelist.

        Args:
            addr: The address to be added.

        Returns:
            A copy of the updated whitelist if the address was added,
            False if the address already exists.
        """
        if addr in self._white_list:
            return False
        self._white_list.append(addr)
        return list(self._white_list)

    def del_white_list(self, addr: int) -> Union[List[int], bool]:
        """
        Remove an address from the whitelist.

        Args:
            addr: The address to be deleted.

        Returns:
            A copy of the updated whitelist if the address was removed,
            False if the address does not exist.
        """
        if addr not in self._white_list:
            return False
        self._white_list.remove(addr)
        return list(self._white_list)

    def recv(self, info: Dict[str, Any]) -> Union[str, bool]:
        """
        Receive information if the sender's address is on the whitelist.

        Args:
            info: Dictionary containing 'addr' (int) and 'content' (str).

        Returns:
            The content of the message if the address is whitelisted,
            False otherwise.
        """
        if info["addr"] in self._white_list:
            self._receive_struct = info
            return info["content"]
        return False

    def send(self, info: Dict[str, Any]) -> None:
        """
        Send information (store it in the send struct).

        Args:
            info: Dictionary containing 'addr' and 'content'.

        Returns:
            None.
        """
        self._send_struct = info

    def show(self, type: str) -> Union[Dict[str, Any], bool]:
        """
        Retrieve the stored send or receive structure.

        Args:
            type: The type of struct to return ('send' or 'receive').

        Returns:
            The corresponding struct dictionary if type is valid,
            False otherwise.
        """
        if type == "send":
            return self._send_struct
        if type == "receive":
            return self._receive_struct
        return False
```