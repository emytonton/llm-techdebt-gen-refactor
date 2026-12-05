import PyPDF2

class PDFHandler:
    """
    The class allows merging multiple PDF files into one and extracting text from PDFs using PyPDF2 library.
    """

    def __init__(self, filepaths):
        """
        Initializes the PDFHandler with a list of file paths.
        
        :param filepaths: list of str, paths to the PDF files to be processed.
        """
        self.filepaths = filepaths

    def merge_pdfs(self, output_filepath):
        """
        Merge multiple PDF files into one and save to the specified output path.

        :param output_filepath: str, output file path to save to
        :return: str, "Merged PDFs saved at {output_filepath}" if successfully merged
        >>> handler = PDFHandler(['a.pdf', 'b.pdf'])
        >>> handler.merge_pdfs('out.pdf')
        Merged PDFs saved at out.pdf
        """
        merger = PyPDF2.PdfMerger()
        try:
            for fp in self.filepaths:
                merger.append(fp)
            
            with open(output_filepath, 'wb') as f:
                merger.write(f)
        finally:
            merger.close()
            
        return f"Merged PDFs saved at {output_filepath}"

    def extract_text_from_pdfs(self):
        """
        Extract text from each PDF file.

        :return: pdf_texts: list of str, each element is the text of one pdf file
        >>> handler = PDFHandler(['a.pdf', 'b.pdf'])
        >>> handler.extract_text_from_pdfs()
        ['Test a.pdf', 'Test b.pdf']
        """
        pdf_texts = []
        for fp in self.filepaths:
            with open(fp, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                # Use join() for efficiency and handle potential None returns from extract_text()
                text = "".join(page.extract_text() or "" for page in reader.pages)
                pdf_texts.append(text)
        return pdf_texts
