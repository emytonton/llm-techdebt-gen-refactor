```python
import openpyxl
import os


class ExcelProcessor:
    """
    This is a class for processing excel files, including reading and writing excel data,
    as well as processing specific operations and saving as a new excel file.
    """

    def __init__(self):
        pass

    def read_excel(self, file_name):
        """
        Reading data from Excel files
        :param file_name: str, Excel file name to read
        :return: list of data, Data in Excel (list of tuples)
        """
        workbook = openpyxl.load_workbook(file_name)
        sheet = workbook.active
        data = []
        for row in sheet.iter_rows(values_only=True):
            data.append(row)
        return data

    def write_excel(self, data, file_name):
        """
        Write data to the specified Excel file
        :param data: list, Data to be written (list of iterables)
        :param file_name: str, Excel file name to write to
        :return: 0 or 1, 1 represents successful writing, 0 represents failed writing
        """
        try:
            workbook = openpyxl.Workbook()
            sheet = workbook.active
            for row in data:
                sheet.append(row)
            workbook.save(file_name)
            return 1
        except Exception:
            return 0

    def process_excel_data(self, N, save_file_name):
        """
        Change the specified column in the Excel file to uppercase
        :param N: int, The serial number of the column that want to change (1-indexed)
        :param save_file_name: str, source file name
        :return: (int, str), The former is the return value of write_excel, while the latter is the saved file name of the processed data
        """
        data = self.read_excel(save_file_name)
        processed_data = []
        for row in data:
            row_list = list(row)
            if 1 <= N <= len(row_list):
                cell_value = row_list[N - 1]
                if isinstance(cell_value, str):
                    row_list[N - 1] = cell_value.upper()
            processed_data.append(tuple(row_list))

        base, ext = os.path.splitext(save_file_name)
        new_file_name = f"{base}_processed{ext}"
        write_result = self.write_excel(processed_data, new_file_name)
        return write_result, new_file_name
```