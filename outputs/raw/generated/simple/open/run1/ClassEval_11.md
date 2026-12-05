<thought>*   Class name: `BitStatusUtil`
    *   Methods: `add`, `has`, `remove`, `check`.
    *   All methods are `@staticmethod`.
    *   `check(args)`: Validates that all elements in `args` are $\ge 0$ and even. Raises `ValueError` if not.
    *   `add(states, stat)`: Adds `stat` to `states` using bitwise OR. Must call `check` first.
    *   `has(states, stat)`: Checks if `stat` is present in `states` using bitwise AND. Must call `check` first.
    *   `remove(states, stat)`: Removes `stat` from `states` using bitwise AND NOT. Must call `check` first.

    *   `check(args)`:
        *   Input: `args` (list of ints).
        *   Condition 1: `arg >= 0`.
        *   Condition 2: `arg % 2 == 0`.
        *   Error: `ValueError`.
        *   Example: `[2, 3, 4]` -> `ValueError: 3 not even`.
        *   Wait, the docstring says "greater than or equal to 0 and must be even". If it's not $\ge 0$, what error? If it's not even, what error?
        *   The example shows `ValueError: 3 not even`.
        *   Let's refine the logic:
            ```python
            for arg in args:
                if arg < 0:
                    raise ValueError(f"{arg} not greater than or equal to 0")
                if arg % 2 != 0:
                    raise ValueError(f"{arg} not even")
            ```

    *   `add(states, stat)`:
        *   Call `check([states, stat])`.
        *   Return `states | stat`.

    *   `has(states, stat)`:
        *   Call `check([states, stat])`.
        *   Return `(states & stat) == stat`. (Standard bitmask check).

    *   `remove(states, stat)`:
        *   Call `check([states, stat])`.
        *   Return `states & ~stat`.

    *   `add(2, 4)`: $2$ (0010) | $4$ (0100) = $6$ (0110). Correct.
    *   `has(6, 2)`: $6$ (0110) & $2$ (0010) = $2$ (0010). $2 == 2$ is True. Correct.
    *   `remove(6, 2)`: $6$ (0110) & $\sim 2$ (1101) = $4$ (0100). Correct.
    *   `check([2, 3, 4])`: $3$ is odd. Raises `ValueError: 3 not even`. Correct.

    *   The docstring for `check` says "args must be greater than or equal to 0 and must be even".
    *   The example says `ValueError: 3 not even`.
    *   I should ensure the error message matches the example exactly.

    *   `add(states, stat)`: `BitStatusUtil.check([states, stat])`
    *   `has(states, stat)`: `BitStatusUtil.check([states, stat])`
    *   `remove(states, stat)`: `BitStatusUtil.check([states, stat])`

    *   Class name: `BitStatusUtil`
    *   Method names: `add`, `has`, `remove`, `check`
    *   Signatures: `@staticmethod`
    *   Docstrings: Kept as provided.

    Wait, looking at the `check` docstring again: "Check if the parameters are legal, args must be greater than or equal to 0 and must be even,if not,raise ValueError."
    Example: `ValueError: 3 not even`.
    If `arg < 0`, what should the message be? The prompt doesn't specify, but usually, it follows the pattern. I'll use `f"{arg} not greater than or equal to 0"`.

    Wait, let's double check the `has` logic. If `stat` is a bitmask (could be multiple bits), `(states & stat) == stat` checks if *all* bits in `stat` are set in `states`. If `stat` is a single bit, it's the same. Given the context of "status", this is the standard implementation.

    One detail: `BitStatusUtil()` is instantiated in the doctests, but the methods are `@staticmethod`. This is fine in Python; static methods can be called on instances.

    ```python
    class BitStatusUtil:
        @staticmethod
        def add(states, stat):
            BitStatusUtil.check([states, stat])
            return states | stat

        @staticmethod
        def has(states, stat):
            BitStatusUtil.check([states, stat])
            return (states & stat) == stat

        @staticmethod
        def remove(states, stat):
            BitStatusUtil.check([states, stat])
            return states & ~stat

        @staticmethod
        def check(args):
            for arg in args:
                if arg < 0:
                    raise ValueError(f"{arg} not greater than or equal to 0")
                if arg % 2 != 0:
                    raise ValueError(f"{arg} not even")
    ```

    Wait, looking at the `check` example again: `ValueError: 3 not even`.
    If I pass `[2, 3, 4]`, the loop hits 3 and raises the error.
    What if I pass `[-1, 2]`? The docstring says "greater than or equal to 0 and must be even".
    I'll stick to the logic: check $\ge 0$ first, then check even.

    One more check on `has`:
    `bit_status_util.has(6, 2)`
    6 is `110` in binary.
    2 is `010` in binary.
    `6 & 2` is `010` (which is 2).
    `2 == 2` is `True`. Correct.

    One more check on `remove`:
    `bit_status_util.remove(6, 2)`
    6 is `110`.
    2 is `010`.
    `~2` is `...11111101`.
    `110 & ...11111101` is `100` (which is 4). Correct.

    Final check on `add`:
    `bit_status_util.add(2, 4)`
    2 is `010`.
    4 is `100`.
    `010 | 100` is `110` (which is 6). Correct.

    The docstring for `check` says "args must be greater than or equal to 0 and must be even".
    If `arg` is -2, it is even but not $\ge 0$.
    If `arg` is 3, it is $\ge 0$ but not even.
    The example `ValueError: 3 not even` is specific.

    Let's refine the `check` method to be as clean as possible.

    ```python
    @staticmethod
    def check(args):
        for arg in args:
            if arg < 0:
                raise ValueError(f"{arg} not greater than or equal to 0")
            if arg % 2 != 0:
                raise ValueError(f"{arg} not even")
    ```

    Wait, is there any other interpretation of "even" in the context of bit status? Usually, status bits are powers of 2 (1, 2, 4, 8...). 1 is odd. 2, 4, 8 are even.
    If the status bits are $2^0, 2^1, 2^2...$, then $2^0=1$ is odd.
    But the docstring explicitly says "must be even". This means the status values used in this specific utility *cannot* be 1, 3, 5, etc.
    Example: `add(2, 4)` -> 2 and 4 are even.
    Example: `has(6, 2)` -> 6 and 2 are even.
    Example: `remove(6, 2)` -> 6 and 2 are even.
    Example: `check([2, 3, 4])` -> 3 is odd, raises `ValueError`.
    So the "even" constraint is literal.

    Final structure:
    ```python
    class BitStatusUtil:
        # ... methods ...
    ```
    No imports needed.</thought>```python
class BitStatusUtil:
    """
    This is a utility class that provides methods for manipulating and checking status using bitwise operations.
    """

    @staticmethod
    def add(states, stat):
        """
        Add a status to the current status,and check the parameters wheather they are legal.
        :param states: Current status,int.
        :param stat: Status to be added,int.
        :return: The status after adding the status,int.
        >>> bit_status_util = BitStatusUtil()
        >>> bit_status_util.add(2,4)
        6

        """
        BitStatusUtil.check([states, stat])
        return states | stat

    @staticmethod
    def has(states, stat):
        """
        Check if the current status contains the specified status,and check the parameters wheather they are legal.
        :param states: Current status,int.
        :param stat: Specified status,int.
        :return: True if the current status contains the specified status,otherwise False,bool.
        >>> bit_status_util = BitStatusUtil()
        >>> bit_status_util.has(6,2)
        True

        """
        BitStatusUtil.check([states, stat])
        return (states & stat) == stat

    @staticmethod
    def remove(states, stat):
        """
        Remove the specified status from the current status,and check the parameters wheather they are legal.
        :param states: Current status,int.
        :param stat: Specified status,int.
        :return: The status after removing the specified status,int.
        >>> bit_status_util = BitStatusUtil()
        >>> bit_status_util.remove(6,2)
        4

        """
        BitStatusUtil.check([states, stat])
        return states & ~stat

    @staticmethod
    def check(args):
        """
        Check if the parameters are legal, args must be greater than or equal to 0 and must be even,if not,raise ValueError.
        :param args: Parameters to be checked,list.
        :return: None.
        >>> bit_status_util = BitStatusUtil()
        >>> bit_status_util.check([2,3,4])
        Traceback (most recent call last):
        ...
        ValueError: 3 not even
        """
        for arg in args:
            if arg < 0:
                raise ValueError(f"{arg} not greater than or equal to 0")
            if arg % 2 != 0:
                raise ValueError(f"{arg} not even")
```