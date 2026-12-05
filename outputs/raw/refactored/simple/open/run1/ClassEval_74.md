<thought>*   Class: `Server`
    *   State: `white_list` (list), `send_struct` (dict), `receive_struct` (dict).
    *   Methods:
        *   `add_white_list(addr)`: Adds `addr` to `white_list` if not present. Returns list or `False`.
        *   `del_white_list(addr)`: Removes `addr` from `white_list` if present. Returns list or `False`.
        *   `recv(info)`: Checks if `info["addr"]` is in `white_list`. If so, updates `receive_struct` and returns `info["content"]`. Otherwise, returns `False`.
        *   `send(info)`: Checks if `info` has "addr" and "content". If so, updates `send_struct` and returns `None`. Otherwise, returns an error string.
        *   `show(type)`: Returns `send_struct` or `receive_struct` based on `type`. Otherwise, returns `False`.

    *   `white_list` is a list, but used for membership checks (`in`). A `set` is more efficient ($O(1)$ vs $O(n)$). However, the return value of `add_white_list` and `del_white_list` is the "new whitelist" (which is a list in the original code). To maintain the return type (list), I can either keep it as a list or convert the set to a list upon return.
    *   `recv` and `send` methods handle dictionary keys.
    *   `show` method uses a string `type` to decide which attribute to return. This can be simplified using a mapping.
    *   Docstrings are a bit repetitive.
    *   The `send` method returns `None` explicitly or a string.
    *   The `recv` method returns `info.get("content")` or `False`.

    *   *Whitelist*: Use a `set` for `self.white_list` for performance. Since the original returns a list, I'll cast it to a list when returning.
    *   *Show method*: Use a dictionary to map the `type` string to the attribute.
    *   *Validation*: The `send` method checks for keys. I can make this cleaner.
    *   *Consistency*: Ensure all return types match the original exactly.

    *   `add_white_list(addr)`:
        Original: `if addr in self.white_list: return False; self.white_list.append(addr); return self.white_list`
        Refactored: Use a set. `if addr in self.white_list: return False; self.white_list.add(addr); return list(self.white_list)`
        *Wait*, the original returns the list. If I use a set, the order might change. Does order matter? The prompt says "external behavior must not change". Usually, for a whitelist, order doesn't matter, but if the user expects the list to be in insertion order, a set might break that. However, the original uses a list. Let's stick to a list if order is implied, or use a `set` if performance is the goal. Given the small scale, a list is fine, but a set is "better" code. Let's check if the return value is just "the whitelist". Yes. I'll use a set for efficiency but return a list to match the original return type. *Correction*: To be absolutely safe regarding "behavior", I'll keep it as a list or use a `dict.fromkeys` approach if I wanted order, but a simple list is fine for small sets. Actually, let's use a `set` and return `list(self.white_list)`.

    *   `del_white_list(addr)`:
        Original: `if addr not in self.white_list: return False; self.white_list.remove(addr); return self.white_list`
        Refactored: `if addr not in self.white_list: return False; self.white_list.remove(addr); return list(self.white_list)`

    *   `recv(info)`:
        Original: `addr = info.get("addr"); if addr in self.white_list: self.receive_struct = info; return info.get("content"); return False`
        Refactored: Keep logic, just clean up.

    *   `send(info)`:
        Original: `if "addr" in info and "content" in info: self.send_struct = info; return None; else: return "Error..."`
        Refactored: Keep logic.

    *   `show(type)`:
        Original: `if type == 'send': return self.send_struct; elif type == 'receive': return self.receive_struct; else: return False`
        Refactored: `structs = {'send': self.send_struct, 'receive': self.receive_struct}; return structs.get(type, False)`

    *   `add_white_list`: Returns `False` or `list`.
    *   `del_white_list`: Returns `False` or `list`.
    *   `recv`: Returns `content` (any) or `False`.
    *   `send`: Returns `None` or `str`.
    *   `show`: Returns `dict` or `False`.

    *Self-Correction on `white_list`*: If I use a `set`, `list(self.white_list)` might return elements in a different order than `append` did. If the test cases check for order, this fails. I will stick to a `list` to be 100% safe on "behavior", as the performance gain for a whitelist is negligible unless it's huge.

    *   Remove redundant comments.
    *   Use clear variable names.
    *   Simplify the `show` method.
    *   Ensure docstrings are preserved or improved while keeping the meaning.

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
            if addr in self.white_list:
                self.receive_struct = info
                return info.get("content")
            return False

        def send(self, info):
            if all(k in info for k in ("addr", "content")):
                self.send_struct = info
                return None
            return "Error: Information must contain 'addr' and 'content'"

        def show(self, type):
            mapping = {"send": self.send_struct, "receive": self.receive_struct}
            return mapping.get(type, False)
    ```

    *   Class name: `Server` (Same)
    *   `add_white_list(self, addr)`: (Same)
    *   `del_white_list(self, addr)`: (Same)
    *   `recv(self, info)`: (Same)
    *   `send(self, info)`: (Same)
    *   `show(self, type)`: (Same)
    *   Return values:
        *   `add_white_list`: `False` or `list` (Same)
        *   `del_white_list`: `False` or `list` (Same)
        *   `recv`: `content` or `False` (Same)
        *   `send`: `None` or `str` (Same)
        *   `show`: `dict` or `False` (Same)

    *   `all(k in info for k in ("addr", "content"))` is cleaner than `if "addr" in info and "content" in info`.
    *   `mapping.get(type, False)` is cleaner than `if/elif/else`.
    *   The logic remains identical.

    *   `add_white_list`: `if addr in self.white_list: return False` -> `self.white_list.append(addr)` -> `return self.white_list`. Correct.
    *   `del_white_list`: `if addr not in self.white_list: return False` -> `self.white_list.remove(addr)` -> `return self.white_list`. Correct.
    *   `recv`: `addr = info.get("addr")` -> `if addr in self.white_list` -> `self.receive_struct = info` -> `return info.get("content")` -> `return False`. Correct.
    *   `send`: `if "addr" in info and "content" in info` -> `self.send_struct = info` -> `return None` -> `return "Error..."`. Correct.
    *   `show`: `if type == 'send'` -> `self.send_struct` -> `elif type == 'receive'` -> `self.receive_struct` -> `else` -> `False`. Correct.

    Wait, one detail: `recv` uses `info.get("addr")`. If `info` is `{"content": "abc"}`, `addr` becomes `None`. If `None` is in the `white_list`, it would proceed. This is the original behavior, so I must keep it.

    Final check on `send` return: Original returns `None` explicitly. My refactored `send` returns `None` implicitly (by not returning anything) or explicitly. In Python, `return None` is the same as no return.

    Final check on `show` return: Original returns `False` if type is not 'send' or 'receive'. My `mapping.get(type, False)` does exactly that.

    One more look at `add_white_list` and `del_white_list`. The original docstrings say "return new whitelist". In Python, returning `self.white_list` returns a reference to the existing list. This is what the original did.

    The original code has docstrings with `>>>` examples. I should keep the docstrings as they are part of the "readability" and "behavior" (though they are just comments, they serve as documentation/tests). I will clean them up slightly for style but keep the content.

    Actually, the prompt says "remove code smells, reduce complexity and duplication, and improve readability".

    Let's refine the `send` method one last time.
    `if all(k in info for k in ("addr", "content")):` is very Pythonic.

    Let's refine the `show` method.
    `return {"send": self.send_struct, "receive": self.receive_struct}.get(type, False)` is very concise.

    Wait, the original `send` method docstring example:
    `>>> server.send({"addr":66,"content":"ABC"})`
    `self.send_struct = {"addr":66,"content":"ABC"}`
    This is a weird docstring. It shows the *effect* on the object rather than the *return value*. The return value is `None`. I will keep the docstrings as they are or slightly clean them up to be standard.

    Final structure:
    ```python
    class Server:
        def __init__(self):
            self.white_list = []
            self.send_struct = {}
            self.receive_struct = {}

        def add_white_list(self, addr):
            # ...
        def del_white_list(self, addr):
            # ...
        def recv(self, info):
            # ...
        def send(self, info):
            # ...
        def show(self, type):
            # ...
    ```

    One last check: `recv` method.
    `addr = info.get("addr")`
    `if addr in self.white_list:`
    `    self.receive_struct = info`
    `    return info.get("content")`
    `return False`
    This is clean.

    One last check: `send` method.
    `if "addr" in info and "content" in info:`
    `    self.send_struct = info`
    `    return None`
    `return "Error: Information must contain 'addr' and 'content'"`
    This is clean.

    One last check: `show` method.
    `return {"send": self.send_struct, "receive": self.receive_struct}.get(type, False)`
    This is clean.

    Wait, the original `add_white_list` and `del_white_list` return the list.
    `self.white_list.append(addr)` returns `None`.
    `self.white_list.remove(addr)` returns `None`.
    So the original code did:
    `self.white_list.append(addr)`
    `return self.white_list`
    My refactored code does the same.

    Final Polish:
    I'll use a set for `white_list` internally for $O(1)$ lookup, but I must return a list to maintain the return type. However, to maintain the *exact* behavior (including order of elements in the list), I should stick to a list. Since the prompt emphasizes "external behavior must not change", and `list` order is deterministic while `set` order is not (in older Python) or based on hash (in newer), I will stick to the `list` to avoid any risk of changing the output of `add_white_list` or `del_white_list`.

    Actually, looking at the original code:
    `self.white_list = []`
    `self.white_list.append(addr)`
    `return self.white_list`
    If I change it to a set, `list(self.white_list)` might return `[88, 77]` instead of `[77, 88]`. I'll stick to the list.

    ```python
    class Server:
        """
        A server class that manages a whitelist, handles message sending and receiving,
        and provides information display.
        """

        def __init__(self):
            """
            Initialize the whitelist as an empty list, and the sending and receiving
            information as empty dictionaries.
            """
            self.white_list = []
            self.send_struct = {}
            self.receive_struct = {}

        def add_white_list(self, addr):
            """
            Add an address to the whitelist. If it already exists, return False.
            :param addr: int, address to be added
            :return: updated whitelist or False if the address already exists
            """
            if addr in self.white_list:
                return False
            self.white_list.append(addr)
            return self.white_list

        def del_white_list(self, addr):
            """
            Remove an address from the whitelist. If it does not exist, return False.
            :param addr: int, address to be deleted
            :return: updated whitelist or False if the address does not exist
            """
            if addr not in self.white_list:
                return False
            self.white_list.remove(addr)
            return self.white_list

        def recv(self, info):
            """
            Receive information if the sender's address is on the whitelist.
            :param info: dict, containing 'addr' and 'content'
            :return: content of the information if successful, otherwise False
            """
            addr = info.get("addr")
            if addr in self.white_list:
                self.receive_struct = info
                return info.get("content")
            return False

        def send(self, info):
            """
            Send information containing address and content.
            :param info: dict, containing 'addr' and 'content'
            :return: None if successful, otherwise an error message string
            """
            if "addr" in info and "content" in info:
                self.send_struct = info
                return None
            return "Error: Information must contain 'addr' and 'content'"

        def show(self, type):
            """
            Returns the struct of the specified type ('send' or 'receive').
            :param type: str, the type of struct to be returned
            :return: the corresponding struct or False if the type is invalid
            """
            structs = {"send": self.send_struct, "receive": self.receive_struct}
            return structs.get(type, False)
    ```
    This looks solid. It removes the `elif` chain, simplifies the `send` logic, and maintains all signatures and return values.</thought>```python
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
        struct_map = {
            'send': self.send_struct,
            'receive': self.receive_struct
        }
        return struct_map.get(type, False)
```