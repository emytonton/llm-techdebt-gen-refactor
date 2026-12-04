```python
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.opc.exceptions import PackageNotFoundError


class DocFileHandler:
    """
    This is a class that handles Word documents and provides functionalities for reading, writing, and modifying the content of Word documents.
    """

    def __init__(self, file_path):
        """
        Initializes the DocFileHandler object with the specified file path.
        :param file_path: str, the path to the Word document file.
        """
        self.file_path = file_path

    def read_text(self):
        """
        Reads the content of a Word document and returns it as a string.
        :return: str, the content of the Word document.
        """
        try:
            doc = Document(self.file_path)
        except PackageNotFoundError:
            return ""
        return "\n".join(paragraph.text for paragraph in doc.paragraphs)

    def write_text(self, content, font_size=12, alignment='left'):
        """
        Writes the specified content to a Word document.
        :param content: str, the text content to write.
        :param font_size: int, optional, the font size of the text (default is 12).
        :param alignment: str, optional, the alignment of the text ('left', 'center', or 'right'; default is 'left').
        :return: bool, True if the write operation is successful, False otherwise.
        """
        doc = self._get_document()
        align_value = self._get_alignment_value(alignment)

        for line in content.split("\n"):
            paragraph = doc.add_paragraph()
            paragraph.alignment = align_value
            run = paragraph.add_run(line)
            run.font.size = Pt(font_size)

        return self._save_document(doc)

    def add_heading(self, heading, level=1):
        """
        Adds a heading to the Word document.
        :param heading: str, the text of the heading.
        :param level: int, optional, the level of the heading (1, 2, 3, etc.; default is 1).
        :return: bool, True if the heading is successfully added, False otherwise.
        """
        doc = self._get_document()
        try:
            doc.add_heading(heading, level=level)
        except ValueError:
            return False
        return self._save_document(doc)

    def add_table(self, data):
        """
        Adds a table to the Word document with the specified data.
        :param data: list of lists, the data to populate the table.
        :return: bool, True if the table is successfully added, False otherwise.
        """
        if not data or not isinstance(data, list) or not all(isinstance(row, list) for row in data):
            return False

        doc = self._get_document()
        try:
            table = doc.add_table(rows=len(data), cols=len(data[0]))
            for i, row_data in enumerate(data):
                for j, cell_text in enumerate(row_data):
                    table.cell(i, j).text = str(cell_text)
        except IndexError:
            return False
        return self._save_document(doc)

    def _get_alignment_value(self, alignment):
        """
        Returns the alignment value corresponding to the given alignment string.
        :param alignment: str, the alignment string ('left', 'center', or 'right').
        :return: int, the alignment value.
        """
        alignment_map = {
            'left': WD_PARAGRAPH_ALIGNMENT.LEFT,
            'center': WD_PARAGRAPH_ALIGNMENT.CENTER,
            'right': WD_PARAGRAPH_ALIGNMENT.RIGHT
        }
        return alignment_map.get(alignment.lower(), WD_PARAGRAPH_ALIGNMENT.LEFT)

    def _get_document(self):
        """
        Loads the existing document or creates a new one if the file doesn't exist.
        :return: Document, the python-docx Document object.
        """
        try:
            return Document(self.file_path)
        except PackageNotFoundError:
            return Document()

    def _save_document(self, doc):
        """
        Saves the document to the file path.
        :param doc: Document, the python-docx Document object to save.
        :return: bool, True if save is successful, False otherwise.
        """
        try:
            doc.save(self.file_path)
            return True
        except Exception:
            return False
```