<thought>*   Class name: `Server`
    *   Attributes: `white_list` (list), `send_struct` (dict), `receive_struct` (dict).
    *   Methods: `__init__`, `add_white_list`, `del_white_list`, `recv`, `send`, `show`.

    *   `__init__`:
        *   `self.white_list = []`
        *   `self.send_struct = {}`
        *   `self.receive_struct = {}`

    *   `add_white_list(self, addr)`:
        *   Input: `addr` (int).
        *   Logic: If `addr` is not in `self.white_list`, append it.
        *   Return: The updated `self.white_list` if added, otherwise `False`.

    *   `del_white_list(self, addr)`:
        *   Input: `addr` (int).
        *   Logic: If `addr` is in `self.white_list`, remove it.
        *   Return: The updated `self.white_list` if removed, otherwise `False`.

    *   `recv(self, info)`:
        *   Input: `info` (dict with keys "addr" and "content").
        *   Logic: Check if `info["addr"]` is in `self.white_list`.
        *   If yes: Store the info in `self.receive_struct` (though the docstring says "receive the content", the `show` method implies `receive_struct` stores the data) and return `info["content"]`.
        *   If no: Return `False`.
        *   *Self-correction*: The docstring for `show` says it returns the "struct". The `recv` method should probably update `self.receive_struct` to match the behavior of `send` updating `self.send_struct`.

    *   `send(self, info)`:
        *   Input: `info` (dict with keys "addr" and "content").
        *   Logic: Update `self.send_struct` with `info`.
        *   Return: Nothing (None) if successful. If there's an error (e.g., missing keys), return an error message. However, the docstring example shows `self.send_struct*   Class name: `Server`
    *   Attributes: `white_list` (list), `send_struct` (dict), `receive_struct` (dict).
    *   Methods: `__init__`, `add_white_list`, `del_white_list`, `recv`, `send`, `show`.

    *   `__init__`:
        *   `self.white_list = []`
        *   `self.send_struct = {}`
        *   `self.receive_struct = {}`

    *   `add_white_list(self, addr)`:
        *   Input: `addr` (int).
        *   Logic: If `addr` is not in `self.white_list`, append it.
        *   Return: The updated `self.white_list` if added, otherwise `False`.

    *   `del_white_list(self, addr)`:
        *   Input: `addr` (int).
        *   Logic: If `addr` is in `self.white_list`, remove it.
        *   Return: The updated `self.white_list` if removed, otherwise `False`.

    *   `recv(self, info)`:
        *   Input: `info` (dict with keys "addr" and "content").
        *   Logic: Check if `info["addr"]` is in `self.white_list`.
        *   If yes: Store the info in `self.receive_struct` (though the docstring says "receive the content", the `show` method implies `receive_struct` stores the data) and return `info["content"]`.
        *   If no: Return `False`.
        *   *Self-correction*: The docstring for `show` says it returns the "struct". The `recv` method should probably update `self.receive_struct` to match the behavior of `send` updating `self.send_struct`.

    *   `send(self, info)`:
        *   Input: `info` (dict with keys "addr" and "content").
        *   Logic: Update `self.send_struct` with `info`.
        *   Return: Nothing (None) if successful. If there's an error (e.g., missing keys), return an error message. However, the docstring example shows `self.send_struct = {"addr":66,"content":"ABC"}`, which is a bit ambiguous (it looks like it's describing the state change rather than the return value). Usually, "return nothing" means `return None`.

    *   `show(self, type)`:
        *   Input: `type` (string, 'send' or 'receive').
        *   Logic: If `type == 'send'`, return `self.send_struct`. If `type == 'receive'`, return `self.receive_struct`.
        *   Return: The struct or `False`.

    *   `add_white_list`:
        ```python
        if addr in self.white_list:
            return False
        self.white_list.append(addr)
        return self.white_list
        ```
    *   `del_white_list`:
        ```python
        if addr not in self.white_list:
            return False
        self.white_list.remove(addr)
        return self.white_list
        ```
    *   `recv`:
        ```python
        addr = info.get("addr")
        content = info.get("content")
        if addr in self.white_list:
            self.receive_struct = info
            return content
        return False
        ```
    *   `send`:
        ```python
        if "addr" in info and "content" in info:
            self.send_struct = info
            return None
        else:
            return "Error: Invalid info format"
        ```
    *   `show`:
        ```python
        if type == 'send':
            return self.send_struct
        elif type == 'receive':
            return self.receive_struct
        else:
            return False
        ```

    *   `recv` docstring: "If the address is on the whitelist, receive the content; otherwise, do not receive it".
    *   `show` docstring: "Returns struct of the specified type... 'send' or 'receive'".
    *   This confirms that `recv` should update `self.receive_struct` and `send` should update `self.send_struct`.

    *   `send` docstring: "if successfully sent, return nothing; otherwise, return a string indicating an error message".
    *   Example: `>>> server.send({"addr":66,"content":"ABC"})` followed by `self.send_struct = {"addr":66,"content":"ABC"}`. This is a bit weirdly written in the prompt's docstring (it looks like a state update, not a return value), but the text says "return nothing".

    *   `recv` docstring: `>>> server.recv({"addr":88,"content":"abc"})` -> `abc`.
    *   `show` docstring: `>>> server.show("send")` -> `{"addr":66,"content":"ABC"}`.

    *   `add_white_list`: `[88]` (list) or `False`.
    *   `del_white_list`: `[]` (list) or `False`.
    *   `recv`: `content` (string) or `False`.
    *   `send`: `None` or `error string`.
    *   `show`: `dict` or `False`.

    *   `add_white_list`: `if addr in self.white_list: return False; self.white_list.append(addr); return self.white_list`
    *   `del_white_list`: `if addr not in self.white_list: return False; self.white_list.remove(addr); return self.white_list`
    *   `recv`: `if info.get("addr") in self.white_list: self.receive_struct = info; return info.get("content"); return False`
    *   `send`: `if "addr" in info and "content" in info: self.send_struct = info; return None; return "Error"`
    *   `show`: `if type == 'send': return self.send_struct; elif type == 'receive': return self.receive_struct; return False`

    *   Class name: `Server` (Correct)
    *   Method names: `__init__`, `add_white_list`, `del_white_list`, `recv`, `send`, `show` (Correct)
    *   Signatures: (Correct)
    *   Docstrings: (Included)

    Wait, looking at the `send` docstring example again:
    `>>> server.send({"addr":66,"content":"ABC"})`
    `self.send_struct = {"addr":66,"content":"ABC"}`
    This is not a standard doctest format. It's describing the side effect. I will stick to the textual instruction "return nothing".

    Looking at `recv` again:
    `>>> server.recv({"addr":88,"content":"abc"})`
    `abc`
    This confirms it returns the content.

    Looking at `show` again:
    `>>> server.show("send")`
    `{"addr":66,"content":"ABC"}`
    This confirms it returns the dictionary.

    One detail: `recv` should probably handle the case where `info` doesn't have "addr" or "content" keys to avoid `KeyError`, although the prompt implies `info` is a dictionary containing them. I'll use `.get()` or check keys.

    ```python
    def recv(self, info):
        addr = info.get("addr")
        if addr in self.white_list:
            self.receive_struct = info
            return info.get("content")
        return False
    ```

    ```python
    def send(self, info):
        if "addr" in info and "content" in info:
            self.send_struct = info
            return None
        return "Error: Invalid information"
    ```

    Wait, the `send` docstring says "return nothing". In Python, `return` or `return None` is "nothing".

    Final check on `add_white_list` and `del_white_list`:
    `add_white_list`: "return new whitelist, return False if the address already exists"
    `del_white_list`: "return new whitelist, return False if the address does not exist"

    Everything seems aligned.</thought>```python
class Server:
    """
    This is a class as a server, which handles a white list, message sending and receiving, and information display.
    """

    def __init__(self):
        """
        Initialize the whitelist as an empty list, and initialize the sending and receiving information as an empty dictionary
        """
        self.white_list = []
        self.send_struct = {}
        self.receive_struct = {}

    def add_white_list(self, addr):
        """
        Add an address to the whitelist and do nothing if it already exists
        :param addr: int, address to be added
        :return: new whitelist, return False if the address already exists
        >>> server = Server()
        >>> server.add_white_list(88)
        [88]
        """
        if addr in self.white_list:
            return False
        self.white_list.append(addr)
        return self.white_list

    def del_white_list(self, addr):
        """
        Remove an address from the whitelist and do nothing if it does not exist
        :param addr: int, address to be deleted
        :return: new whitelist, return False if the address does not exist
        >>> server.add_white_list(88)
        >>> server.del_white_list(88)
        []
        """
        if addr not in self.white_list:
            return False
        self.white_list.remove(addr)
        return self.white_list

    def recv(self, info):
        """
        Receive information containing address and content. If the address is on the whitelist, receive the content; otherwise, do not receive it
        :param info: dict, information dictionary containing address and content
        :return: if successfully received, return the content of the infomation; otherwise, return False
        >>> server.recv({"addr":88,"content":"abc"})
        abc
        """
        addr = info.get("addr")
        if addr in self.white_list:
            self.receive_struct = info
            return info.get("content")
        return False

    def send(self, info):
        """
        Send information containing address and content
        :param info: dict, information dictionary containing address and content
        :return: if successfully sent, return nothing; otherwise, return a string indicating an error message
        >>> server.send({"addr":66,"content":"ABC"})
        self.send_struct = {"addr":66,"content":"ABC"}
        """
        if "addr" in info and "content" in info:
            self.send_struct = info
            return None
        else:
            return "Error: Information must contain 'addr' and 'content'"

    def show(self, type):
        """
        Returns struct of the specified type
        :param type: string, the type of struct to be returned, which can be 'send' or 'receive'
        :return: if type is equal to 'send' or 'receive', return the corresponding struct; otherwise, return False
        >>> server.recv({"addr":88,"content":"abc"})
        >>> server.send({"addr":66,"content":"ABC"})
        >>> server.show("send")
        {"addr":66,"content":"ABC"}
        """
        if type == 'send':
            return self.send_struct
        elif type == 'receive':
            return self.receive_struct
        else:
            return False
```