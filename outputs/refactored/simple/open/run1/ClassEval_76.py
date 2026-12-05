from typing import List, Dict

class SignInSystem:
    """
    A system to manage user sign-in states, allowing for adding users, 
    signing in/out, and tracking sign-in status.
    """

    def __init__(self) -> None:
        """
        Initialize the sign-in system with an empty user registry.
        """
        self.users: Dict[str, bool] = {}

    def add_user(self, username: str) -> bool:
        """
        Add a user to the sign-in system if the user does not already exist.
        The initial sign-in state is set to False.

        :param username: The username to be added.
        :return: True if the user was added successfully, False if the user already exists.
        """
        if username in self.users:
            return False
        
        self.users[username] = False
        return True

    def sign_in(self, username: str) -> bool:
        """
        Sign in a user if they exist in the system.

        :param username: The username to be signed in.
        :return: True if the user was signed in successfully, False if the user does not exist.
        """
        if username not in self.users:
            return False
        
        self.users[username] = True
        return True

    def check_sign_in(self, username: str) -> bool:
        """
        Check if a specific user is currently signed in.

        :param username: The username to be checked.
        :return: True if the user exists and is signed in, False otherwise.
        """
        return self.users.get(username, False)

    def all_signed_in(self) -> bool:
        """
        Check if all registered users are currently signed in.

        :return: True if all users are signed in (or if no users exist), False otherwise.
        """
        return all(self.users.values())

    def all_not_signed_in(self) -> List[str]:
        """
        Retrieve a list of all usernames that are not currently signed in.

        :return: A list of usernames who are not signed in.
        """
        return [username for username, signed_in in self.users.items() if not signed_in]
