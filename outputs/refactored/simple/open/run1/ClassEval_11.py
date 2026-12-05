from typing import List

class BitStatusUtil:
    """
    A utility class that provides methods for manipulating and checking status 
    using bitwise operations.
    """

    @staticmethod
    def add(states: int, stat: int) -> int:
        """
        Add a status to the current status and validate that parameters are legal.

        :param states: Current status (int).
        :param stat: Status to be added (int).
        :return: The status after adding the status (int).
        >>> BitStatusUtil.add(2, 4)
        6
        """
        BitStatusUtil.check([states, stat])
        return states | stat

    @staticmethod
    def has(states: int, stat: int) -> bool:
        """
        Check if the current status contains the specified status and validate 
        that parameters are legal.

        :param states: Current status (int).
        :param stat: Specified status (int).
        :return: True if the current status contains the specified status, otherwise False (bool).
        >>> BitStatusUtil.has(6, 2)
        True
        """
        BitStatusUtil.check([states, stat])
        return (states & stat) == stat

    @staticmethod
    def remove(states: int, stat: int) -> int:
        """
        Remove the specified status from the current status and validate 
        that parameters are legal.

        :param states: Current status (int).
        :param stat: Specified status (int).
        :return: The status after removing the specified status (int).
        >>> BitStatusUtil.remove(6, 2)
        4
        """
        BitStatusUtil.check([states, stat])
        return states & ~stat

    @staticmethod
    def check(args: List[int]) -> None:
        """
        Check if the parameters are legal. Arguments must be greater than or 
        equal to 0 and must be even; otherwise, raise ValueError.

        :param args: Parameters to be checked (list of ints).
        :return: None.
        :raises ValueError: If an argument is negative or not even.
        >>> BitStatusUtil.check([2, 3, 4])
        Traceback (most recent call last):
        ...
        ValueError: 3 not even
        """
        for arg in args:
            if arg < 0:
                raise ValueError(f"{arg} not greater than or equal to 0")
            if arg % 2 != 0:
                raise ValueError(f"{arg} not even")
