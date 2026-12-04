```python
from __future__ import annotations

from typing import Dict, List


class SignInSystem:
    """
    A system for managing user sign-in status.

    This class provides functionality to add users, sign them in,
    check their sign-in status, and retrieve lists of users based on
    their sign-in state.
    """

    def __init__(self) -> None:
        """
        Initialize the sign-in system with an empty user registry.
        """
        # Maps username (str) to sign-in status (bool).
        # True indicates the user is signed in; False indicates not signed in.
        self._users: Dict[str, bool] = {}

    def add_user(self, username: str) -> bool:
        """
        Add a user to the sign-in system.

        The user is added with an initial sign-in status of False (not signed in).
        If the user already exists, no changes are made.

        :param username: The username to be added.
        :return: True if the user was added successfully, False if the user already exists.
        >>> signInSystem = SignInSystem()
        >>> signInSystem.add_user("mike")
        True
        >>> signInSystem.add_user("mike")
        False
        """
        if username in self._users:
            return False
        self._users[username] = False
        return True

    def sign_in(self, username: str) -> bool:
        """
        Sign in a user.

        Changes the user's status to True (signed in) if the user exists.
        If the user does not exist, no changes are made.

        :param username: The username to be signed in.
        :return: True if the user was signed in successfully, False if the user does not exist.
        >>> signInSystem = SignInSystem()
        >>> signInSystem.add_user("mike")
        True
        >>> signInSystem.sign_in("mike")
        True
        >>> signInSystem.sign_in("mik")
        False
        """
        if username not in self._users:
            return False
        self._users[username] = True
        return True

    def check_sign_in(self, username: str) -> bool:
        """
        Check if a user is currently signed in.

        Returns False if the user does not exist or is not signed in.

        :param username: The username to be checked.
        :return: True if the user exists and is signed in, False otherwise.
        >>> signInSystem = SignInSystem()
        >>> signInSystem.check_sign_in("jack")
        False
        >>> signInSystem.add_user("jack")
        True
        >>> signInSystem.check_sign_in("jack")
        False
        >>> signInSystem.sign_in("jack")
        True
        >>> signInSystem.check_sign_in("jack")
        True
        """
        return self._users.get(username, False)

    def all_signed_in(self) -> bool:
        """
        Check if all registered users are signed in.

        Returns True if there are no users (vacuously true) or if every user is signed in.

        :return: True if all users are signed in, False otherwise.
        >>> signInSystem = SignInSystem()
        >>> signInSystem.add_user("jack")
        True
        >>> signInSystem.sign_in("jack")
        True
        >>> signInSystem.all_signed_in()
        True
        """
        return all(self._users.values())

    def all_not_signed_in(self) -> List[str]:
        """
        Get a list of usernames that are not signed in.

        The list preserves the insertion order of the users.

        :return: A list of usernames that are not signed in.
        >>> signInSystem = SignInSystem()
        >>> signInSystem.add_user("a")
        True
        >>> signInSystem.add_user("b")
        True
        >>> signInSystem.all_not_signed_in()
        ['a', 'b']
        """
        return [user for user, signed_in in self._users.items() if not signed_in]
```