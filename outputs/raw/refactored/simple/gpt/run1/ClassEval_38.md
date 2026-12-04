```python
import logging
import os
from pathlib import Path
from typing import Any, List, Optional, Tuple, Union

import openpyxl
from openpyxl.workbook import Workbook
from openpyxl.worksheet.worksheet import Worksheet

# Configure module logger
logger = logging.getLogger(__name__)

# Constants for return codes
SUCCESS = 1
FAILURE = 0
EMPTY_DATA: List[List[Any]] = []


class ExcelProcessor:
    """
    A class for processing Excel files, including reading and writing Excel data,
    as well as processing specific operations and saving as a new Excel file.
    """

    def __init__(self) -> None:
        """Initialize the ExcelProcessor."""
        pass

    def read_excel(self, file_name: Union[str, Path]) -> List[List[Any]]:
        """
        Read data from an Excel file.

        :param file_name: Excel file name or path to read
        :return: List of rows, where each row is a list of cell values.
                 Returns empty list on error.
        """
        try:
            file_path = Path(file_name)
            if not file_path.exists():
                logger.error("File not found: %s", file_path)
                return EMPTY_DATA

            workbook = openpyxl.load_workbook(file_path)
            sheet: Worksheet = workbook.active
            data = [list(row) for row in sheet.iter_rows(values_only=True)]
            return data
        except openpyxl.utils.exceptions.InvalidFileException as e:
            logger.error("Invalid Excel file format: %s", e)
            return EMPTY_DATA
        except PermissionError as e:
            logger.error("Permission denied reading file: %s", e)
            return EMPTY_DATA
        except Exception as e:
            logger.exception("Unexpected error reading Excel file: %s", e)
            return EMPTY_DATA

    def write_excel(self, data: List[List[Any]], file_name: Union[str, Path]) -> int:
        """
        Write data to the specified Excel file.

        :param data: List of rows to write, where each row is a list of cell values
        :param file_name: Excel file name or path to write to
        :return: 1 for success, 0 for failure
        """
        if not data:
            logger.warning("Attempted to write empty data to %s", file_name)
            return FAILURE

        try:
            file_path = Path(file_name)
            file_path.parent.mkdir(parents=True, exist_ok=True)

            workbook: Workbook = openpyxl.Workbook()
            sheet: Worksheet = workbook.active

            for row in data:
                sheet.append(row)

            workbook.save(file_path)
            logger.info("Successfully wrote data to %s", file_path)
            return SUCCESS
        except PermissionError as e:
            logger.error("Permission denied writing file: %s", e)
            return FAILURE
        except OSError as e:
            logger.error("OS error writing Excel file: %s", e)
            return FAILURE
        except Exception as e:
            logger.exception("Unexpected error writing Excel file: %s", e)
            return FAILURE

    def process_excel_data(self, N: int, save_file_name: Union[str, Path]) -> Tuple[int, str]:
        """
        Convert the specified column in the Excel file to uppercase and save as a new file.

        :param N: 1-based index of the column to convert to uppercase
        :param save_file_name: Source file name to process
        :return: Tuple of (write_result, new_file_name) where write_result is 1 for success,
                 0 for failure, and new_file_name is the processed file name or empty string on failure
        """
        if N < 1:
            logger.error("Column index must be >= 1, got %d", N)
            return FAILURE, ""

        data = self.read_excel(save_file_name)
        if not data:
            logger.error("No data read from %s", save_file_name)
            return FAILURE, ""

        # Convert column N (1-indexed) to uppercase
        column_index = N - 1
        for row in data:
            if column_index < len(row):
                cell_value = row[column_index]
                if cell_value is not None:
                    row[column_index] = str(cell_value).upper()

        # Generate new file name
        source_path = Path(save_file_name)
        new_file_name = f"{source_path.stem}_processed{source_path.suffix}"

        write_result = self.write_excel(data, new_file_name)
        if write_result == FAILURE:
            return FAILURE, ""

        return write_result, new_file_name
```