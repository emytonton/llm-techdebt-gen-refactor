```python
import json
import os
from typing import Any, Dict, Union


class JSONProcessor:
    """
    A class to process JSON files, including reading, writing, and modifying JSON data.
    
    Return codes:
        SUCCESS = 1
        NOT_FOUND = 0
        ERROR = -1
    """
    
    # Return code constants for readability
    SUCCESS = 1
    NOT_FOUND = 0
    ERROR = -1

    def read_json(self, file_path: str) -> Union[Dict[str, Any], int]:
        """
        Read a JSON file and return the data.

        :param file_path: Path to the JSON file.
        :return: Dictionary with JSON data if successful,
                 NOT_FOUND (0) if file does not exist,
                 ERROR (-1) if an error occurs during reading.
        """
        if not os.path.exists(file_path):
            return self.NOT_FOUND

        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError, IOError):
            return self.ERROR

    def write_json(self, data: Dict[str, Any], file_path: str) -> int:
        """
        Write data to a JSON file.

        :param data: Dictionary to write as JSON.
        :param file_path: Path to the JSON file.
        :return: SUCCESS (1) if write succeeds, ERROR (-1) otherwise.
        """
        try:
            with open(file_path, 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=2)
            return self.SUCCESS
        except (OSError, IOError, TypeError):
            return self.ERROR

    def process_json(self, file_path: str, remove_key: str) -> int:
        """
        Read a JSON file, remove a specified key, and write the modified data back.

        :param file_path: Path to the JSON file.
        :param remove_key: Key to remove from the JSON object.
        :return: SUCCESS (1) if key was removed and file written,
                 NOT_FOUND (0) if file doesn't exist, read error, or key not present.
        """
        data = self.read_json(file_path)
        
        # Early return for read failures (NOT_FOUND or ERROR both map to 0 per spec)
        if not isinstance(data, dict):
            return self.NOT_FOUND

        if remove_key not in data:
            return self.NOT_FOUND

        del data[remove_key]
        
        write_result = self.write_json(data, file_path)
        return self.SUCCESS if write_result == self.SUCCESS else self.NOT_FOUND
```