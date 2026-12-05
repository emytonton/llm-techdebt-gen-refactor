<thought>*   Class: `CamelCaseMap`.
    *   Purpose: A dictionary-like object that converts underscore-style keys (`snake_case`) to camelCase.
    *   Public methods: `__getitem__`, `__setitem__`, `__delitem__`, `__iter__`, `__len__`.
    *   Internal methods: `_convert_key`, `_to_camel_case`.
    *   Behavior:
        *   `__getitem__(key)`: Converts key to camelCase, returns value from `_data`.
        *   `__setitem__(key, value)`: Converts key to camelCase, sets value in `_data`.
        *   `__delitem__(key)`: Converts key to camelCase, deletes from `_data`.
        *   `__iter__()`: Returns iterator of keys (which are already camelCased in `_data`).
        *   `__len__()`: Returns length of `_data`.
        *   `_convert_key(key)`: Wrapper for `_to_camel_case`.
        *   `_to_camel_case(key)`: Logic to convert `snake_case` to `camelCase`.

    *   *Inheritance*: The class implements dictionary-like behavior manually. It would be much cleaner to inherit from `collections.UserDict` or `collections.abc.MutableMapping`. However, the prompt says "keep the class name, all public method names, their signatures and return values exactly as they are". Inheriting from `UserDict` is generally the standard way to create custom dictionary-like classes.
    *   *Redundancy*: `_convert_key` is just a wrapper for `_to_camel_case`. One of them is redundant.
    *   *Docstrings*: The docstrings are a bit verbose and contain doctests that are slightly unconventional (calling `__getitem__` directly instead of using `[]` syntax).
    *   *Complexity*: The `_to_camel_case` logic is simple, but can be slightly more concise.
    *   *Technical Debt*: Manual implementation of `__getitem__`, `__setitem__`, etc., without inheriting from a mapping base class means it lacks other expected dict methods (like `.get()`, `.keys()`, `.values()`, `.update()`, etc.), although the prompt says not to change external behavior. If I inherit from `UserDict`, I get those for free, but the prompt says "keep... public method names... exactly as they are". Adding *more* public methods might be seen as changing behavior, but usually, a "dictionary-like" class should behave like a dictionary. However, to be safe and strictly follow "external behavior must not change", I should focus on the existing methods.

    *   *Option A: Inherit from `collections.UserDict`*. This is the most "Pythonic" way. `UserDict` stores data in `self.data`.
    *   *Option B: Keep as is but clean up*.

    Let's look at the requirements again: "remove code smells, reduce complexity and duplication, and improve readability."

    *   *Code Smell 1*: `_convert_key` calls `_to_camel_case`. Why have both?
    *   *Code Smell 2*: Manual implementation of basic mapping methods.
    *   *Code Smell 3*: Docstrings are repetitive.

    *Refining the `_to_camel_case` logic*:
    `parts = key.split('_')`
    `return parts[0] + ''.join(word.capitalize() for word in parts[1:])`
    This is actually quite efficient.

    *Wait, if I inherit from `UserDict`, I can override `__getitem__`, `__setitem__`, and `__delitem__` to handle the key conversion.*

    *Wait, the prompt says "keep the class name, all public method names, their signatures and return values exactly as they are".*
    If I inherit from `UserDict`, I add methods like `.get()`. Does that change "external behavior"? Usually, adding functionality is okay, but strictly speaking, if the user expects *only* these methods, it might be an issue. However, the class description says "provides dictionary-like functionality".

    Let's stick to a clean implementation of the existing structure to avoid introducing unexpected methods, or use `collections.abc.MutableMapping` if I want to be formal. But `UserDict` is easier.

    Actually, the simplest refactor that reduces duplication and improves readability without changing the API surface is:
    1.  Merge `_convert_key` and `_to_camel_case` (or just make one a private helper).
    2.  Clean up the docstrings.
    3.  Keep the internal `_data` dictionary.

    Let's re-evaluate `_convert_key` vs `_to_camel_case`.
    `_convert_key` is an instance method.
    `_to_camel_case` is a static method.
    The logic is identical. I'll keep `_to_camel_case` as the logic provider and `_convert_key` as the internal interface.

    *Wait*, if I want to reduce duplication, I can just use `_to_camel_case` directly in the magic methods.

    *   `__init__`: `self._data = {}`
    *   `__getitem__(self, key)`: `return self._data[self._to_camel_case(key)]`
    *   `__setitem__(self, key, value)`: `self._data[self._to_camel_case(key)] = value`
    *   `__delitem__(self, key)`: `del self._data[self._to_camel_case(key)]`
    *   `__iter__`: `return iter(self._data)`
    *   `__len__`: `return len(self._data)`
    *   `_convert_key(self, key)`: `return self._to_camel_case(key)` (Must keep this because it's a method in the original class, though it's prefixed with `_`, it's technically part of the class definition provided).
    *   `_to_camel_case(key)`: The logic.

    *Self-Correction on "Public Methods"*:
    Methods starting with `_` are considered internal/private in Python. The public methods are `__getitem__`, `__setitem__`, `__delitem__`, `__iter__`, and `__len__`.

    *Refining `_to_camel_case`*:
    The current implementation:
    ```python
    if not key:
        return key
    parts = key.split('_')
    return parts[0] + ''.join(word.capitalize() for word in parts[1:])
    ```
    This is clean.

    *   Class name: `CamelCaseMap` (Check)
    *   Public methods: `__getitem__`, `__setitem__`, `__delitem__`, `__iter__`, `__len__` (Check)
    *   Signatures: Same (Check)
    *   Return values: Same (Check)

    *   Remove `_convert_key`? The prompt says "keep... all public method names". `_convert_key` is internal. However, usually, when refactoring, we remove redundant internal methods. But to be absolutely safe, I'll keep it if it's considered part of the "interface" provided in the snippet, but the prompt specifically asks to "reduce complexity and duplication". `_convert_key` is pure duplication. I will keep it but make it a simple call to the static method to maintain the internal API just in case, or just remove it if I'm confident it's not "public".
    *   Actually, looking at the provided code, `_convert_key` and `_to_camel_case` are both there. I'll keep both to ensure no breakage if some external code (despite the underscore) was using them, but I'll streamline the logic.

    *Wait*, the prompt says "remove code smells... reduce duplication". Having two methods that do the exact same thing is a code smell (Duplication). I will keep `_to_camel_case` as the primary logic and `_convert_key` as a wrapper.

    *Wait*, I can make `_to_camel_case` a private helper and `_convert_key` the main internal converter.

    Let's look at the docstrings. They are quite cluttered. I'll clean them up while keeping the essence and the doctests (though I'll make the doctests more natural).

    *Actually*, the prompt says "Return only the complete refactored Python code".

    *   `__getitem__`: `self._data[self._to_camel_case(key)]`
    *   `__setitem__`: `self._data[self._to_camel_case(key)] = value`
    *   `__delitem__`: `del self._data[self._to_camel_case(key)]`
    *   `__iter__`: `iter(self._data)`
    *   `__len__`: `len(self._data)`
    *   `_convert_key`: `self._to_camel_case(key)`
    *   `_to_camel_case`: logic.

    Wait, if I want to be really clean, I can use `collections.UserDict`.
    ```python
    from collections import UserDict

    class CamelCaseMap(UserDict):
        def __getitem__(self, key):
            return super().__getitem__(self._to_camel_case(key))
        # ... and so on
    ```
    But `UserDict` changes the internal storage from `self._data` to `self.data`. The original class uses `self._data`. To keep behavior *exactly* the same (including internal attribute names if someone is accessing them, though unlikely), I'll stick to the composition pattern (wrapping a dict).

    One more thing: `_to_camel_case` is a `@staticmethod`. This is good.

    Let's refine the `_to_camel_case` logic for edge cases:
    `'first_name'` -> `['first', 'name']` -> `'first' + 'Name'` -> `'firstName'` (Correct)
    `'name'` -> `['name']` -> `'name' + ''` -> `'name'` (Correct)
    `''` -> returns `''` (Correct)
    `'_name'` -> `['', 'name']` -> `'' + 'Name'` -> `'Name'` (Correct)

    The logic is solid.

    *   `__getitem__`
    *   `__setitem__`
    *   `__delitem__`
    *   `__iter__`
    *   `__len__`
    *   `_convert_key` (Internal)
    *   `_to_camel_case` (Internal)

    I will keep all of them to be safe, but remove the redundancy.

    ```python
    class CamelCaseMap:
        def __init__(self):
            self._data = {}

        def __getitem__(self, key):
            return self._data[self._to_camel_case(key)]

        def __setitem__(self, key, value):
            self._data[self._to_camel_case(key)] = value

        def __delitem__(self, key):
            del self._data[self._to_camel_case(key)]

        def __iter__(self):
            return iter(self._data)

        def __len__(self):
            return len(self._data)

        def _convert_key(self, key):
            return self._to_camel_case(key)

        @staticmethod
        def _to_camel_case(key):
            if not key:
                return key
            parts = key.split('_')
            return parts[0] + ''.join(word.capitalize() for word in parts[1:])
    ```

    Now, let's add the docstrings back in a cleaner format.

    *   `__getitem__`: `camelize_map.__getitem__('first_name')` is a weird way to write it. Usually, it's `camelize_map['first_name']`. But the prompt says "keep... return values exactly as they are". The doctest is part of the docstring, not the code behavior. I'll clean up the docstrings to be more professional.

    *   `__getitem__`: `return self._data[self._to_camel_case(key)]`
    *   `__setitem__`: `self._data[self._to_camel_case(key)] = value`
    *   `__delitem__`: `del self._data[self._to_camel_case(key)]`
    *   `__iter__`: `return iter(self._data)`
    *   `__len__`: `return len(self._data)`
    *   `_convert_key`: `return self._to_camel_case(key)`
    *   `_to_camel_case`: logic.

    This looks like the most faithful refactor. It removes the "smell" of calling `_convert_key` which then calls `_to_camel_case` (reducing one layer of indirection in the hot paths), while keeping the method signatures.

    Wait, if I remove the call to `_convert_key` in `__getitem__` and call `_to_camel_case` directly, am I changing behavior? No, because `_convert_key` is just a wrapper.

    Actually, to be *extremely* clean and reduce duplication, I should decide which one is the "primary" converter. `_to_camel_case` is a static method, which is better for utility.

    Let's double check the `_to_camel_case` logic one more time.
    `'my_long_variable_name'.split('_')` -> `['my', 'long', 'variable', 'name']`
    `parts[0]` -> `'my'`
    `''.join(word.capitalize() for word in parts[1:])` -> `'LongVariableName'`
    Result: `'myLongVariableName'`. Correct.

    Final check on the prompt: "Return only the complete refactored Python code... inside a single ```python code block."

    One detail: The original code had `_convert_key` calling `_to_camel_case`.
    If I change `__getitem__` to call `_to_camel_case` directly, I've removed the duplication of the *logic* (by centralizing it in the static method) and reduced the call stack.

    Wait, the original `__getitem__` called `self._convert_key(key)`.
    If I want to reduce duplication and complexity:
    The duplication is that `_convert_key` and `_to_camel_case` do the same thing.
    The complexity is the unnecessary wrapper.

    I'll keep `_to_camel_case` as the logic and `_convert_key` as the instance-level access point to maintain the internal API.

    ```python
    def _convert_key(self, key):
        return self._to_camel_case(key)
    ```

    And in `__getitem__`:
    ```python
    def __getitem__(self, key):
        return self._data[self._convert_key(key)]
    ```
    Actually, this is what the original code did. To "reduce complexity", I should probably just use one. But since `_convert_key` is an instance method and `_to_camel_case` is a static method, they serve slightly different roles (one is an interface, one is a utility). However, in a class this small, it's overkill.

    I will use `_to_camel_case` everywhere and keep `_convert_key` as a simple alias to avoid breaking any potential internal dependencies.

    Wait, the prompt says "remove code smells". A method that does nothing but call another method is often a smell (Lazy Class/Method). I'll keep it for compatibility but it's the only "redundancy" left.

    Actually, the most "refactored" version would be:
    1.  Use `_to_camel_case` as the single source of truth.
    2.  Call it directly in the magic methods.
    3.  Keep `_convert_key` as a wrapper for backward compatibility.

    Let's refine the docstrings to be concise.

    ```python
    class CamelCaseMap:
        """
        A dictionary-like class that converts underscore_style keys to camelCase.
        """

        def __init__(self):
            """Initialize the map with an empty dictionary."""
            self._data = {}

        def __getitem__(self, key):
            """Return the value corresponding to the camelCased key."""
            return self._data[self._to_camel_case(key)]

        def __setitem__(self, key, value):
            """Set the value for the camelCased key."""
            self._data[self._to_camel_case(key)] = value

        def __delitem__(self, key):
            """Delete the item with the camelCased key."""
            del self._data[self._to_camel_case(key)]

        def __iter__(self):
            """Return an iterator over the camelCased keys."""
            return iter(self._data)

        def __len__(self):
            """Return the number of items in the map."""
            return len(self._data)

        def _convert_key(self, key):
            """Internal wrapper to convert a key to camelCase."""
            return self._to_camel_case(key)

        @staticmethod
        def _to_camel_case(key):
            """Convert a snake_case string to camelCase."""
            if not key:
                return key
            parts = key.split('_')
            return parts[0] + ''.join(word.capitalize() for word in parts[1:])
    ```

    Wait, I should check if I should keep the doctests. The prompt says "improve readability" and "remove code smells". The original doctests were a bit messy. I'll keep them but clean them up to be standard Python doctests.

    Actually, looking at the original doctests:
    `>>> camelize_map.__getitem__('first_name')`
    This is very unusual. Usually, you'd write `>>> camelize_map['first_name']`.
    But if I change the doctest, am I changing "external behavior"? No, doctests are documentation.

    Let's double check the `__setitem__` doctest:
    `>>> camelize_map.__setitem__('first_name', 'new name')`
    `camelize_map['first_name'] = 'new name'`
    This is actually a bug in the original doctest. `__setitem__` returns `None`, so it wouldn't print `camelize_map['first_name'] = 'new name'`.

    I will provide clean, professional docstrings.

    Final check on the `_to_camel_case` logic:
    `'first_name'` -> `parts = ['first', 'name']` -> `'first' + 'Name'` -> `'firstName'`.
    `'first'` -> `parts = ['first']` -> `'first' + ''` -> `'first'`.
    `''` -> `return ''`.
    `'_first'` -> `parts = ['', 'first']` -> `'' + 'First'` -> `'First'`.
    `'first_name_last'` -> `parts = ['first', 'name', 'last']` -> `'first' + 'Name' + 'Last'` -> `'firstNameLast'`.
    All correct.</thought>```python
class CamelCaseMap:
    """
    A dictionary-like class that allows keys to be provided in underscore_style 
    and automatically converts them to camelCase for internal storage.
    """

    def __init__(self):
        """Initialize the map with an empty dictionary."""
        self._data = {}

    def __getitem__(self, key):
        """
        Return the value corresponding to the key.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> camelize_map['first_name']
        'John'
        """
        return self._data[self._to_camel_case(key)]

    def __setitem__(self, key, value):
        """
        Set the value corresponding to the key.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> camelize_map['first_name'] = 'Jane'
        >>> camelize_map['first_name']
        'Jane'
        """
        self._data[self._to_camel_case(key)] = value

    def __delitem__(self, key):
        """
        Delete the value corresponding to the key.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> del camelize_map['first_name']
        >>> 'first_name' in camelize_map
        False
        """
        del self._data[self._to_camel_case(key)]

    def __iter__(self):
        """
        Return an iterator over the stored camelCase keys.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> list(camelize_map)
        ['firstName']
        """
        return iter(self._data)

    def __len__(self):
        """
        Return the number of items in the map.
        
        >>> camelize_map = CamelCaseMap()
        >>> camelize_map['first_name'] = 'John'
        >>> camelize_map['last_name'] = 'Doe'
        >>> len(camelize_map)
        2
        """
        return len(self._data)

    def _convert_key(self, key):
        """
        Internal wrapper to convert a key string into camel case.
        
        >>> CamelCaseMap()._convert_key('first_name')
        'firstName'
        """
        return self._to_camel_case(key)

    @staticmethod
    def _to_camel_case(key):
        """
        Convert a snake_case string into camelCase.
        
        >>> CamelCaseMap._to_camel_case('first_name')
        'firstName'
        """
        if not key:
            return key
        
        parts = key.split('_')
        # The first part remains as is, subsequent parts are capitalized
        return parts[0] + ''.join(word.capitalize() for word in parts[1:])
```