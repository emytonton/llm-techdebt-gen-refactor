import json
from typing import Dict, Any, Optional

class CookiesUtil:
    """
    Utility class for managing and manipulating cookies, providing methods
    for retrieving, saving, and loading cookie data from a file.
    """

    def __init__(self, cookies_file: str):
        """
        Initializes the CookiesUtil with the specified cookies file.
        :param cookies_file: The path to the cookies file.
        """
        self.cookies_file = cookies_file
        self.cookies: Optional[Dict[str, Any]] = None

    def get_cookies(self, reponse: Dict[str, Any]) -> None:
        """
        Extracts cookies from the specified response and saves them to the cookies file.
        :param reponse: The response dictionary containing a 'cookies' key.
        """
        self.cookies = reponse.get('cookies', {})
        self._save_cookies()

    def load_cookies(self) -> Optional[Dict[str, Any]]:
        """
        Loads the cookies from the cookies file into the internal cookies data.
        :return: The loaded cookies data.
        """
        try:
            with open(self.cookies_file, 'r') as f:
                self.cookies = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.cookies = {}
        
        return self.cookies

    def _save_cookies(self) -> bool:
        """
        Saves the current cookies data to the cookies file.
        :return: True if the save operation was successful, False otherwise.
        """
        try:
            with open(self.cookies_file, 'w') as f:
                json.dump(self.cookies, f)
            return True
        except Exception:
            return False
