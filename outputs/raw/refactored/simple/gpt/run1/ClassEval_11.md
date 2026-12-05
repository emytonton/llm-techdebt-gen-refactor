```python
class BitStatusUtil:
    """
    Utility class for manipulating and checking status flags using bitwise operations.
    All status values must be non-negative even integers.
    """

    @staticmethod
    def add(states, stat):
        """
        Add a status flag to the current status.

        :param states: Current status (int).
        :param stat: Status flag to add (int).
        :return: New status with the flag added (int).
        >>> BitStatusUtil.add(2, 4)
        6
        """
        BitStatusUtil.check([states, stat])
        return states | stat

    @staticmethod
    def has(states, stat):
        """
        Check if the current status contains the specified status flag.

        :param states: Current status (int).
        :param stat: Status flag to check (int).
        :return: True if the flag is present, False otherwise (bool).
        >>> BitStatusUtil.has(6, 2)
        True
        """
        BitStatusUtil.check([states, stat])
        return (states & stat) == stat

    @staticmethod
    def remove(states, stat):
        """
        Remove a status flag from the current status.

        :param states: Current status (int).
        :param stat: Status flag to remove (int).
        :return: New status with the flag removed (int).
        >>> BitStatusUtil.remove(6, 2)
        4
        """
        BitStatusUtil.check([states, stat])
        return states & ~stat

    @staticmethod
    def check(args):
        """
        Validate that all arguments are non-negative even integers.

        :param args: List of integers to validate.
        :raises ValueError: If any argument is negative or odd.
        >>> BitStatusUtil.check([2, 3, 4])
        Traceback (most recent call last):
        ...
        ValueError: 3 not even
        """
        for arg in args:
            if arg < 0:
                raise ValueError(f"{arg} < 0")
            if arg % 2 != 0:
                raise ValueError(f"{arg} not even")
```