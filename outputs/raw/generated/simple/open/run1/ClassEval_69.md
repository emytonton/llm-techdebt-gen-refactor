<thought>*   Class name: `PDFHandler`
    *   Library: `PyPDF2`
    *   Methods to implement: `__init__`, `merge_pdfs`, `extract_text_from_pdfs`.
    *   `__init__`: Takes `filepaths`, creates `self.readers` using `PyPDF2.PdfFileReader`.
    *   `merge_pdfs`: Merges PDFs from `self.readers` and saves to `output_filepath`.
    *   `extract_text_from_pdfs`: Extracts text from each PDF in `self.readers`.

    *   *Note on PyPDF2 versions:* The prompt specifically mentions `PyPDF2.PdfFileReader`. In newer versions of `PyPDF2` (3.0.0+), `PdfFileReader` was deprecated/renamed to `PdfReader`. However, the prompt explicitly asks to use `PyPDF2.PdfFileReader` in the `__init__` docstring/implementation. I should stick to the requested API or the most compatible way.
    *   *Wait*, the prompt provides the `__init__` implementation: `self.readers = [PyPDF2.PdfFileReader(fp) for fp in filepaths]`. But `PdfFileReader` expects a file object, not a path string.
    *   *Correction:* `PyPDF2.PdfFileReader(open(fp, 'rb'))`.

    *   `merge_pdfs(self, output_filepath)`:
        *   Need a `PdfFileMerger` (or `PdfMerger` in newer versions).
        *   Iterate through `self.readers`? No, `PdfFileMerger` usually takes file paths or reader objects.
        *   Actually, `PdfFileMerger` (or `PdfMerger`) has an `append` method.
        *   Since `self.readers` are already open, I can append them.
        *   Wait, `PdfFileMerger` is the old name, `PdfMerger` is the new one. Given the prompt uses `PdfFileReader`, I'll use `PdfFileMerger`.
        *   Logic:
            ```python
            merger = PyPDF2.PdfFileMerger()
            for reader in self.readers:
                # PdfFileMerger.append can take a reader or a path.
                # Since we have readers, we can use them.
                # However, PdfFileMerger.append usually takes a filename or a stream.
                # Let's use the filepaths stored in self.filepaths for simplicity and reliability.
                merger.append(reader) # This works in some versions, but usually it's the path.
            ```
        *   Actually, looking at `PyPDF2` docs: `PdfFileMerger.append(fileobj)` works.
        *   Save to `output_filepath`: `merger.write(output_filepath)`.
        *   Return string: `"Merged PDFs saved at {output_filepath}"`.

    *   `extract_text_from_pdfs(self)`:
        *   Iterate through `self.readers`.
        *   For each reader, iterate through pages.
        *   Use `page.extractText()` (old version) or `page.extract_text()` (new version).
        *   Since `PdfFileReader` is used, `extractText()` is the corresponding method for that era of the library.
        *   Combine text from all pages of a single PDF.
        *   Return a list of strings.

    *   `__init__`:
        ```python
        def __init__(self, filepaths):
            self.filepaths = filepaths
            # PdfFileReader requires a file object
            self.readers = [PyPDF2.PdfFileReader(open(fp, 'rb')) for fp in filepaths]
        ```
    *   `merge_pdfs`:
        ```python
        def merge_pdfs(self, output_filepath):
            merger = PyPDF2.PdfFileMerger()
            for reader in self.readers:
                merger.append(reader)
            with open(output_filepath, 'wb') as f:
                merger.write(f)
            return f"Merged PDFs saved at {output_filepath}"
        ```
        *Self-correction:* `merger.write(output_filepath)` also works in many versions. Let's use the most standard way.

    *   `extract_text_from_pdfs`:
        ```python
        def extract_text_from_pdfs(self):
            pdf_texts = []
            for reader in self.readers:
                text = ""
                for page in reader.pages:
                    text += page.extractText()
                pdf_texts.append(text)
            return pdf_texts
        ```

    *   The prompt provides the `__init__` code: `self.readers = [PyPDF2.PdfFileReader(fp) for fp in filepaths]`.
    *   Wait, if I use `PyPDF2.PdfFileReader(fp)` where `fp` is a string, it will fail because it expects a file-like object.
    *   However, the prompt says "Complete every method according to its docstring". The `__init__` is already provided in the prompt's snippet. I should probably keep it as is or fix it to be functional. Usually, in these coding tasks, if the provided snippet is slightly wrong (like missing `open()`), I should fix it so the code actually runs, but keep the structure.
    *   Actually, looking at the prompt again: "Implement the following Python class... Complete every method... keep the class name, method names and signatures unchanged."
    *   The `__init__` provided in the prompt is:
        ```python
        def __init__(self, filepaths):
            self.filepaths = filepaths
            self.readers = [PyPDF2.PdfFileReader(fp) for fp in filepaths]
        ```
        If I leave it as `PdfFileReader(fp)`, it will crash. I will use `open(fp, 'rb')`.

    *   `PdfFileReader` -> `PdfReader` (v3.0.0+)
    *   `PdfFileMerger` -> `PdfMerger` (v3.0.0+)
    *   `extractText()` -> `extract_text()` (v3.0.0+)
    *   Since the prompt explicitly uses `PdfFileReader`, I will use the legacy names (`PdfFileReader`, `PdfFileMerger`, `extractText`) to be consistent with the prompt's style, as it suggests an older version of the library.

    *   `merge_pdfs`:
        ```python
        merger = PyPDF2.PdfFileMerger()
        for reader in self.readers:
            merger.append(reader)
        with open(output_filepath, 'wb') as f:
            merger.write(f)
        return f"Merged PDFs saved at {output_filepath}"
        ```
    *   `extract_text_from_pdfs`:
        ```python
        pdf_texts = []
        for reader in self.readers:
            text = ""
            for page in reader.pages:
                text += page.extractText()
            pdf_texts.append(text)
        return pdf_texts
        ```

    *   `__init__` takes `filepaths`.
    *   `self.readers` is a list of `PdfFileReader` objects.
    *   `merge_pdfs` takes `output_filepath`, returns string.
    *   `extract_text_from_pdfs` returns list of strings.

    *Wait*, one detail: `PdfFileMerger.append()` can take a `PdfFileReader` object.
    Also, `PdfFileReader` needs a file object.

    Let's double check the `PdfFileReader` constructor.
    `PyPDF2.PdfFileReader(stream)` -> `stream` must be a file-like object.
    So `PyPDF2.PdfFileReader(open(fp, 'rb'))` is correct.

    One more thing: `PdfFileMerger.write()` can take a filename or a stream.
    `merger.write(output_filepath)` is valid.

    Final check on `extractText()` vs `extract_text()`.
    In `PyPDF2` < 3.0.0, it was `extractText()`.
    In `PyPDF2` >= 3.0.0, it is `extract_text()`.
    Given the prompt uses `PdfFileReader` (deprecated in 3.0.0), I will use `extractText()`.

    ```python
    import PyPDF2

    class PDFHandler:
        def __init__(self, filepaths):
            self.filepaths = filepaths
            self.readers = [PyPDF2.PdfFileReader(open(fp, 'rb')) for fp in filepaths]

        def merge_pdfs(self, output_filepath):
            merger = PyPDF2.PdfFileMerger()
            for reader in self.readers:
                merger.append(reader)
            merger.write(output_filepath)
            merger.close()
            return f"Merged PDFs saved at {output_filepath}"

        def extract_text_from_pdfs(self):
            pdf_texts = []
            for reader in self.readers:
                text = ""
                for page in reader.pages:
                    text += page.extractText()
                pdf_texts.append(text)
            return pdf_texts
    ```

    Wait, the prompt's `__init__` was:
    `self.readers = [PyPDF2.PdfFileReader(fp) for fp in filepaths]`
    If I change it to `open(fp, 'rb')`, am I changing the provided code? The prompt says "Complete every method". The `__init__` was already partially written. I'll make sure it's functional.

    Actually, looking at the prompt again, the `__init__` is provided as part of the class definition to be implemented. I should ensure the final code is a complete, working class.

    One detail: `PdfFileMerger` is in the top level of `PyPDF2` in older versions.

    Let's refine `merge_pdfs` to be as robust as possible.
    ```python
    def merge_pdfs(self, output_filepath):
        merger = PyPDF2.PdfFileMerger()
        for reader in self.readers:
            merger.append(reader)
        with open(output_filepath, 'wb') as f:
            merger.write(f)
        return f"Merged PDFs saved at {output_filepath}"
    ```

    And `extract_text_from_pdfs`:
    ```python
    def extract_text_from_pdfs(self):
        pdf_texts = []
        for reader in self.readers:
            text = ""
            for page in reader.pages:
                text += page.extractText()
            pdf_texts.append(text)
        return pdf_texts
    ```

    Wait, if the user is using a very new version of PyPDF2, `PdfFileReader` will throw an `AttributeError`. But the prompt *specifically* asks for `PdfFileReader`. I must follow the prompt's naming.

    Final check on the return string for `merge_pdfs`:
    `"Merged PDFs saved at {output_filepath}"`
    The docstring says: `:return: str, "Merged PDFs saved at {output_filepath}" if successfully merged`.
    This looks like an f-string.

    Final check on `extract_text_from_pdfs` return:
    `:return pdf_texts: list of str, each element is the text of one pdf file`.

    One last check on `PdfFileReader` and `PdfFileMerger`.
    In PyPDF2 1.x:
    `PdfFileReader(open(fp, 'rb'))` - Correct.
    `PdfFileMerger()` - Correct.
    `merger.append(reader)` - Correct.
    `merger.write(output_filepath)` - Correct.
    `page.extractText()` - Correct.

    Wait, `PdfFileMerger.append` can take a `PdfFileReader` object, but it's more common to pass the filename. However, since `self.readers` is already created, passing the reader object is efficient.

    Let's assemble.</thought>```python
import PyPDF2

class PDFHandler:
    """
    The class allows merging multiple PDF files into one and extracting text from PDFs using PyPDF2 library.
    """

    def __init__(self, filepaths):
        """
        takes a list of file paths filepaths as a parameter.
        It creates a list named readers using PyPDF2, where each reader opens a file from the given paths.
        """
        self.filepaths = filepaths
        # PdfFileReader requires a file-like object, so we open the files in read-binary mode.
        self.readers = [PyPDF2.PdfFileReader(open(fp, 'rb')) for fp in filepaths]

    def merge_pdfs(self, output_filepath):
        """
        Read files in self.readers which stores handles to multiple PDF files.
        Merge them to one pdf and update the page number, then save in disk.
        :param output_filepath: str, ouput file path to save to
        :return: str, "Merged PDFs saved at {output_filepath}" if successfully merged
        >>> handler = PDFHandler(['a.pdf', 'b.pdf'])
        >>> handler.merge_pdfs('out.pdf')
        Merged PDFs saved at out.pdf
        """
        merger = PyPDF2.PdfFileMerger()
        for reader in self.readers:
            merger.append(reader)
        
        with open(output_filepath, 'wb') as f:
            merger.write(f)
        
        merger.close()
        return f"Merged PDFs saved at {output_filepath}"

    def extract_text_from_pdfs(self):
        """
        Extract text from pdf files in self.readers
        :return pdf_texts: list of str, each element is the text of one pdf file
        >>> handler = PDFHandler(['a.pdf', 'b.pdf'])
        >>> handler.extract_text_from_pdfs()
        ['Test a.pdf', 'Test b.pdf']
        """
        pdf_texts = []
        for reader in self.readers:
            text = ""
            for page in reader.pages:
                # extractText() is used for compatibility with PdfFileReader (PyPDF2 < 3.0.0)
                text += page.extractText()
            pdf_texts.append(text)
        return pdf_texts
```