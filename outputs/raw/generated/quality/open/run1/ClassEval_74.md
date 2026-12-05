<thought>*   Class name: `Server`
    *   Attributes: `white_list` (list), `send_struct` (dict), `receive_struct` (dict).
    *   Methods:
        *   `__init__`: Initialize attributes.
        *   `add_white_list(addr)`: Add `addr` to `white_list` if not present. Return new list or `False`.
        *   `del_white_list(addr)`: Remove `addr` from `white_list` if present. Return new list or `False`.
        *   `recv(info)`: Check if `info['addr']` is in `white_list`. If yes, store in `receive_struct` and return `info['content']`. Otherwise, return `False`.
        *   `send(info)`: Store `info` in `send_struct`. Return `None` (nothing) on success, or an error message on failure.
        *   `show(type)`: Return `send_struct` or `receive_struct` based on `type`. Return `False` otherwise.

    *   `add_white_list(addr)`:
        *   Check if `addr` in `self.white_list`.
        *   If yes, return `False`.
        *   If no, append `addr` and return `self.white_list`.

    *   `del_white_list(addr)`:
        *   Check if `addr` in `self.white_list`.
        *   If no, return `False`.
        *   If yes, remove `addr` and return `self.white_list`.

    *   `recv(info)`:
        *   Extract `addr` and `content` from `info`.
        *   Check if `addr` is in `self.white_list`.
        *   If yes, update `self.receive_struct = info` and return `content`.
        *   If no, return `False`.

    *   `send(info)`:
        *   The docstring says "return nothing" on success.
        *   The example shows `self.send_struct = {"addr":66,"content":"ABC"}`.
        *   Wait, the example `>>> server.send({"addr":66,"content":"ABC"})` followed by `self.send_struct = ...` is a bit ambiguous. Usually, `>>>` shows the call and the next line shows the return value. But `self.send_struct = ...` looks like an assignment. However, the docstring says "return nothing".
        *   Let's assume it updates the internal state and returns `None`.
        *   What constitutes a failure? The docstring says "otherwise, return a string indicating an error message". Since there are no specific constraints on `info` provided in the prompt other than it being a dict containing address and content, I should check if the keys "addr" and "content" exist.

    *   `show(type)`:
        *   If `type == 'send'`, return `self.send_struct`.
        *   If `type == 'receive'`, return `self.receive_struct`.
        *   Otherwise, return `False`.

    *   `recv` logic: The docstring says "receive the content". It doesn't explicitly say to store it in `receive_struct`, but the `show` method refers to a "receive" struct. So I must store the `info` in `self.receive_struct`.
    *   `send` logic: Store `info` in `self.send_struct`.
    *   Error handling in `send`: If `info` is missing keys, return an error message.

    *   PEP 8 compliance.
    *   Clear names.
    *   No deep nesting.
    *   No unused variables.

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
        if "addr" not in info or "content" not in info:
            return "Invalid information format"
        self.send_struct = info
        return None
        ```
    *   `show`:
        ```python
        if type == 'send':
            return self.send_struct
        if type == 'receive':
            return self.receive_struct
        return False
        ```

    *   `recv` example: `server.recv({"addr":88,"content":"abc"})` returns `"abc"`.
    *   `send` example: `server.send({"addr":66,"content":"ABC"})` returns nothing (None).
    *   `show` example: `server.show("send")` returns `{"addr":66,"content":"ABC"}`.

    Wait, looking at the `send` example again:
    `>>> server.send({"addr":66,"content":"ABC"})`
    `self.send_struct = {"addr":66,"content":"ABC"}`
    This is very strange formatting for a doctest. Usually, the line after `>>>` is the return value. But `self.send_struct = ...` is an assignment. I will stick to the docstring text: "if successfully sent, return nothing; otherwise, return a string indicating an error message".

    *   `add_white_list`: returns list or False. Correct.
    *   `del_white_list`: returns list or False. Correct.
    *   `recv`: returns content or False. Correct.
    *   `send`: returns None or error string. Correct.
    *   `show`: returns dict or False. Correct.

    *   `info` is a dict.
    *   `addr` is an int.
    *   `type` is a string.

    One detail: `recv` should probably check if `info` is actually a dictionary and contains the keys before accessing them to avoid `KeyError`.

    ```python
    def recv(self, info):
        addr = info.get("addr")
        content = info.get("content")
        if addr is not None and addr in self.white_list:
            self.receive_struct = info
            return content
        return False
    ```

    Actually, the prompt says "Receive information containing address and content". I'll assume the input `info` is a dictionary as specified.

    Let's refine `send` to be robust:
    ```python
    def send(self, info):
        if not isinstance(info, dict) or "addr" not in info or "content" not in info:
            return "Error: Invalid information format"
        self.send_struct = info
        return None
    ```

    Wait, the prompt says "Return only the complete Python code of the class".

    Final check on `recv`:
    If `addr` is in `white_list`, return `content`.
    If `addr` is not in `white_list`, return `False`.
    What if `info` doesn't have `addr`? `info.get("addr")` returns `None`. `None` is likely not in `white_list`. So it returns `False`. This is safe.

    Final check on `show`:
    `type` is a reserved keyword in Python. I should use `type_` or just keep it as `type` since the prompt explicitly says "keep the class name, method names and signatures unchanged". I will keep it as `type`.

    Final check on `add_white_list` and `del_white_list`:
    `add_white_list`: "return False if the address already exists".
    `del_white_list`: "return False if the address does not exist".
    Both return the new whitelist on success.

    ```python
    class Server:
        def __init__(self):
            self.white_list = []
            self.send_struct = {}
            self.receive_struct = {}

        def add_white_list(self, addr):
            if addr in self.white_list:
                return False
            self.white_list.append(addr)
            return self.white_list

        def del_white_list(self, addr):
            if addr not in self.white_list:
                return False
            self.white_list.remove(addr)
            return self.white_list

        def recv(self, info):
            addr = info.get("addr")
            content = info.get("content")
            if addr in self.white_list:
                self.receive_struct = info
                return content
            return False

        def send(self, info):
            if "addr" not in info or "content" not in info:
                return "Invalid information format"
            self.send_struct = info
            return None

        def show(self, type):
            if type == 'send':
                return self.send_struct
            if type == 'receive':
                return self.receive_struct
            return False
    ```

    Wait, one more look at `recv`. If `addr` is in `white_list`, it returns `content`. If `content` happens to be `False` or `None`, it might be ambiguous, but the docstring says "return the content".

    One more look at `send`. "return nothing" usually means `return None` or just `return`.

    One more look at `show`. "if type is equal to 'send' or 'receive', return the corresponding struct; otherwise, return False".

    The logic seems solid.

    Wait, the `send` example:
    `>>> server.send({"addr":66,"content":"ABC"})`
    `self.send_struct = {"addr":66,"content":"ABC"}`
    This is really weird. If I return `self.send_struct`, it would match the output. But the docstring says "return nothing". I will prioritize the text "return nothing" over the potentially poorly formatted example.

    Actually, looking at the `recv` example:
    `>>> server.recv({"addr":88,"content":"abc"})`
    `abc`
    This confirms that the line after `>>>` is the return value.
    So for `send`:
    `>>> server.send({"addr":66,"content":"ABC"})`
    `self.send_struct = {"addr":66,"content":"ABC"}`
    This implies the return value is the string `"self.send_struct = {"addr":66,"content":"ABC"}"`? No, that's impossible. It's more likely a typo in the prompt's example and it meant to show the state change or it's just a poorly written example. I'll stick to "return nothing".

    Wait, if I return `None`, the doctest output is usually empty.
    If I return the string `"self.send_struct = ..."` that would be bizarre.
    I'll stick to the explicit instruction: "if successfully sent, return nothing".

    Final check on `recv` again:
    `>>> server.recv({"addr":88,"content":"abc"})`
    `abc`
    This means `recv` returns the content.

    Final check on `show`:
    `>>> server.show("send")`
    `{"addr":66,"content":"ABC"}`
    This means `show` returns the dictionary.

    Everything aligns.</thought>```python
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
        content = info.get("content")
        if addr in self.white_list:
            self.receive_struct = info
            return content
        return False

    def send(self, info):
        """
        Send information containing address and content
        :param info: dict, information dictionary containing address and content
        :return: if successfully sent, return nothing; otherwise, return a string indicating an error message
        >>> server.send({"addr":66,"content":"ABC"})
        self.send_struct = {"addr":66,"content":"ABC"}
        """
        if "addr" not in info or "content" not in info:
            return "Error: Information must contain 'addr' and 'content'"
        self.send_struct = info
        return None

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
        if type == 'receive':
            return self.receive_struct
        return False
```