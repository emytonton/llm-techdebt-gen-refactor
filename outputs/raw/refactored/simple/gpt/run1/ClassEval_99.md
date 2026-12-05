```python
import zipfile
import os
from typing import List, Optional, Callable, Any, Tuple, Type


class ZipFileProcessor:
    """
    This is a compressed file processing class that provides the ability to read and decompress compressed files
    """

    def __init__(self, file_name: str) -> None:
        """
        Initialize file name
        :param file_name:string
        """
        self.file_name = file_name

    def read_zip_file(self) -> Optional[zipfile.ZipFile]:
        """
        Get open file object
        :return:If successful, returns the open file object; otherwise, returns None
        >>> zfp = ZipFileProcessor("aaa.zip")
        >>> file = zfp.read_zip_file()
        """
        try:
            return zipfile.ZipFile(self.file_name, 'r')
        except (zipfile.BadZipFile, FileNotFoundError, OSError):
            return None

    def _execute_with_zip_file(
        self,
        operation: Callable[[zipfile.ZipFile], Any],
        caught_exceptions: Tuple[Type[BaseException], ...]
    ) -> bool:
        """
        Internal helper to open the zip file, execute an operation within a context manager,
        and handle exceptions uniformly.
        """
        zip_file = self.read_zip_file()
        if zip_file is None:
            return False

        try:
            with zip_file:
                operation(zip_file)
            return True
        except caught_exceptions:
            return False

    def extract_all(self, output_path: str) -> bool:
        """
        Extract all zip files and place them in the specified path
        :param output_path: string, The location of the extracted file
        :return: True or False, representing whether the extraction operation was successful
        >>> zfp = ZipFileProcessor("aaa.zip")
        >>> zfp.extract_all("result/aaa")
        """
        return self._execute_with_zip_file(
            operation=lambda zf: zf.extractall(output_path),
            caught_exceptions=(zipfile.BadZipFile, OSError, PermissionError)
        )

    def extract_file(self, file_name: str, output_path: str) -> bool:
        """
        Extract the file with the specified name from the zip file and place it in the specified path
        :param file_name:string, The name of the file to be uncompressed
        :param output_path:string, The location of the extracted file
        :return: True or False, representing whether the extraction operation was successful
        >>> zfp = ZipFileProcessor("aaa.zip")
        >>> zfp.extract_file("bbb.txt", "result/aaa")
        """
        return self._execute_with_zip_file(
            operation=lambda zf: zf.extract(file_name, output_path),
            caught_exceptions=(KeyError, zipfile.BadZipFile, OSError, PermissionError)
        )

    def create_zip_file(self, files: List[str], output_file_name: str) -> bool:
        """
        Compress the specified file list into a zip file and place it in the specified path
        :param files:list of string, List of files to compress
        :param output_file_name: string, Specified output path
        :return:True or False, representing whether the compression operation was successful
        >>> zfp = ZipFileProcessor("aaa.zip")
        >>> zfp.create_zip_file(["bbb.txt", "ccc,txt", "ddd.txt"], "output/bcd")
        """
        try:
            with zipfile.ZipFile(output_file_name, 'w') as zipf:
                for file in files:
                    if not os.path.exists(file):
                        return False
                    zipf.write(file, os.path.basename(file))
            return True
        except (OSError, FileNotFoundError, PermissionError):
            return False
```