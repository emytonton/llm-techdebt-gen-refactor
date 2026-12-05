from datetime import datetime
from typing import List, Dict, Any


class Chat:
    """
    A chat system that manages users and their sent messages.
    """

    def __init__(self) -> None:
        """
        Initialize the Chat with an empty dictionary of users.
        """
        # users maps username (str) to a list of sent messages (List[Dict])
        self.users: Dict[str, List[Dict[str, Any]]] = {}

    def add_user(self, username: str) -> bool:
        """
        Add a new user to the Chat.

        :param username: The user's name.
        :return: True if the user was added, False if the user already exists.
        """
        if username in self.users:
            return False
        
        self.users[username] = []
        return True

    def remove_user(self, username: str) -> bool:
        """
        Remove a user from the Chat.

        :param username: The user's name.
        :return: True if the user was removed, False if the user was not found.
        """
        if username not in self.users:
            return False
            
        del self.users[username]
        return True

    def send_message(self, sender: str, receiver: str, message: str) -> bool:
        """
        Send a message from a user to another user. 
        Messages are stored in the sender's history.

        :param sender: The sender's name.
        :param receiver: The receiver's name.
        :param message: The message content.
        :return: True if the message was sent, False if sender or receiver is not in the Chat.
        """
        if sender not in self.users or receiver not in self.users:
            return False

        message_data = self._create_message_payload(sender, receiver, message)
        self.users[sender].append(message_data)
        return True

    def get_messages(self, username: str) -> List[Dict[str, Any]]:
        """
        Get all messages sent by a specific user.

        :param username: The user's name.
        :return: A list of message dictionaries. Returns an empty list if the user is not found.
        """
        return self.users.get(username, [])

    def _create_message_payload(self, sender: str, receiver: str, message: str) -> Dict[str, Any]:
        """
        Helper method to construct the message data structure.
        """
        return {
            'sender': sender,
            'receiver': receiver,
            'message': message,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
