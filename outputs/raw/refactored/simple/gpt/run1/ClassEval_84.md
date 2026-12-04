```python
import json
from typing import Any, Union


class TextFileProcessor:
    """
    The class handles reading, writing, and processing text files. It can read the file as JSON, read the raw text,
    write content to the file, and process the file by removing non-alphabetic characters.
    """

    def __init__(self, file_path: str) -> None:
        """
        Initialize the file path.
        :param file_path: str
        """
        self.file_path = file_path

    def _read_raw_content(self) -> str:
        """
        Read and return the raw content of the file.
        :return: str - the content of the file
        """
        with open(self.file_path, 'r') as f:
            return f.read()

    def read_file_as_json(self) -> Union[dict, list, str, int, float, bool, None]:
        """
        Read the self.file_path file as json format.
        if the file content doesn't obey json format, the code will raise error.
        :return data: dict if the file is stored as json format, or str/int/float.. according to the file content otherwise.
        >>> textFileProcessor = TextFileProcessor('test.json')
        >>> textFileProcessor.read_file_as_json()
        {'name': 'test', 'age': 12}
        >>> type(textFileProcessor.read_file_as_json())
        <class 'dict'>
        """
        content = self._read_raw_content()
        return json.loads(content)

    def read_file(self) -> str:
        """
        Read the return the content of self.file_path file.
        :return: the same return as the read() method
        >>> textFileProcessor = TextFileProcessor('test.json')
        >>> textFileProcessor.read_file()
        '{\\n    "name": "test",\\n    "age": 12\\n}'
        """
        return self._read_raw_content()

    def write_file(self, content: Any) -> None:
        """
        Write content into the self.file_path file, and overwrite if the file has already existed.
        :param content: any content
        >>> textFileProcessor = TextFileProcessor('test.json')
        >>> textFileProcessor.write_file('Hello world!')
        >>> textFileProcessor.read_file()
        'Hello world!'
        """
        with open(self.file_path, 'w') as f:
            f.write(str(content))

    def process_file(self) -> str:
        """
        Read the self.file_path file and filter out non-alphabetic characters from the content string.
        Overwrite the after-processed data into the same self.file_path file.
        >>> textFileProcessor = TextFileProcessor('test.json')
        >>> textFileProcessor.read_file()
        '{\\n    "name": "test",\\n    "age": 12\\n}'
        >>> textFileProcessor.process_file()
        'nametestage'
        """
        content = self.read_file()
        filtered = ''.join(ch for ch in content if ch.isalpha())
        self.write_file(filtered)
        return filtered
```