import openpyxl


class ExcelProcessor:
    """
    This is a class for processing excel files, including reading and writing excel data, 
    as well as processing specific operations and saving as a new excel file.
    """

    def read_excel(self, file_name):
        """
        Reading data from Excel files
        :param file_name: str, Excel file name to read
        :return: list of data, Data in Excel
        """
        wb = openpyxl.load_workbook(file_name)
        sheet = wb.active
        return list(sheet.iter_rows(values_only=True))

    def write_excel(self, data, file_name):
        """
        Write data to the specified Excel file
        :param data: list, Data to be written
        :param file_name: str, Excel file name to write to
        :return: 0 or 1, 1 represents successful writing, 0 represents failed writing
        """
        try:
            wb = openpyxl.Workbook()
            sheet = wb.active
            for row in data:
                sheet.append(row)
            wb.save(file_name)
            return 1
        except Exception:
            return 0

    def process_excel_data(self, N, save_file_name):
        """
        Change the specified column in the Excel file to uppercase
        :param N: int, The serial number of the column that want to change
        :param save_file_name: str, source file name
        :return: (int, str), The former is the return value of write_excel, 
                 while the latter is the saved file name of the processed data
        """
        data = self.read_excel(save_file_name)
        col_idx = N - 1
        
        processed_data = [
            tuple(
                val.upper() if i == col_idx and isinstance(val, str) else val 
                for i, val in enumerate(row)
            ) 
            for row in data
        ]
        
        output_file = f"processed_{save_file_name}"
        result = self.write_excel(processed_data, output_file)
        
        return result, output_file
