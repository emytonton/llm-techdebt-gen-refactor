```python
import PyPDF2
from typing import List


class PDFHandler:
    """
    The class allows merging multiple PDF files into one and extracting text from PDFs
    using PyPDF2 library.
    """

    def __init__(self, filepaths: List[str]) -> None:
        """
        Initialize the handler with a list of PDF file paths.

        Args:
            filepaths: List of paths to PDF files.
        """
        self.filepaths = filepaths

    def merge_pdfs(self, output_filepath: str) -> str:
        """
        Read files in self.filepaths, merge them into one PDF, and save to disk.

        Args:
            output_filepath: Output file path to save the merged PDF.

        Returns:
            Success message with the output file path.

        >>> handler = PDFHandler(['a.pdf', 'b.pdf'])
        >>> handler.merge_pdfs('out.pdf')
        Merged PDFs saved at out.pdf
        """
        merger = PyPDF2.PdfFileMerger()
        try:
            for filepath in self.filepaths:
                with open(filepath, 'rb') as file:
                    reader = PyPDF2.PdfFileReader(file)
                    merger.append(reader)
            merger.write(output_filepath)
        finally:
            merger.close()
        return f"Merged PDFs saved at {output_filepath}"

    def extract_text_from_pdfs(self) -> List[str]:
        """
        Extract text from all PDF files.

        Returns:
            List of strings, each element is the text of one PDF file.

        >>> handler = PDFHandler(['a.pdf', 'b.pdf'])
        >>> handler.extract_text_from_pdfs()
        ['Test a.pdf', 'Test b.pdf']
        """
        pdf_texts = []
        for filepath in self.filepaths:
            with open(filepath, 'rb') as file:
                reader = PyPDF2.PdfFileReader(file)
                text_parts = [
                    reader.getPage(page_num).extractText()
                    for page_num in range(reader.numPages)
                ]
                pdf_texts.append(''.join(text_parts))
        return pdf_texts
```