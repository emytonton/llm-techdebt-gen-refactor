<thought>*   Class: `PDFHandler`
    *   Purpose: Merge multiple PDFs and extract text from them using `PyPDF2`.
    *   Methods to implement: `__init__`, `merge_pdfs`, `extract_text_from_pdfs`.
    *   Constraints: Follow PEP 8, maintainable code, keep signatures unchanged, use `PyPDF2`.

    *   `__init__(self, filepaths)`:
        *   Input: `filepaths` (list of strings).
        *   Action: Store `filepaths` and create a list of `PyPDF2.PdfFileReader` objects.
        *   *Note:* `PyPDF2.PdfFileReader` is deprecated in newer versions of `PyPDF2` (replaced by `PdfReader`), but the prompt specifically mentions `PdfFileReader` in the docstring logic. However, for modern `PyPDF2` (3.0.0+), `PdfReader` is the standard. I should check if I should stick strictly to the docstring's wording or use the current API. Usually, in these coding tasks, if the docstring says `PdfFileReader`, it's referring to the older API. But `PdfWriter` is needed for merging.

    *   `merge_pdfs(self, output_filepath)`:
        *   Input: `output_filepath` (string).
        *   Action: Use `PyPDF2.PdfFileMerger` (or `PdfWriter` in newer versions) to merge the files.
        *   Return: A success message string.

    *   `extract_text_from_pdfs(self)`:
        *   Action: Iterate through `self.readers`, extract text from each page of each PDF, and return a list of strings.
        *   Return: `list` of strings.

    *   *PyPDF2 Versioning:*
        *   Old: `PdfFileReader`, `PdfFileMerger`.
        *   New (3.0.0+): `PdfReader`, `PdfWriter` (or `PdfMerger`).
        *   The prompt explicitly says: "It creates a list named readers using PyPDF2, where each reader opens a file from the given paths." and mentions `PdfFileReader` in the `__init__` docstring.
        *   Wait, the `__init__` docstring says: "It creates a list named readers using PyPDF2, where each reader opens a file from the given paths." It doesn't explicitly *force* the use of the class name `PdfFileReader` in the code, but it's implied. However, `PdfFileReader` is deprecated.
        *   Let's look at the `merge_pdfs` logic. `PdfFileMerger` is the classic way to merge.
        *   Let's use the most compatible/standard way. If I use `PdfReader` and `PdfWriter`/`PdfMerger`, it's more modern. But if the test environment uses an old version, `PdfFileReader` is needed.
        *   Actually, looking at the prompt's `__init__` docstring: "It creates a list named readers using PyPDF2...".
        *   Let's use `PyPDF2.PdfReader` and `PyPDF2.PdfMerger` as they are the current standards, but I will check if `PdfFileReader` is strictly required. The prompt says "Complete every method according to its docstring". The docstring for `__init__` says "It creates a list named readers using PyPDF2". It doesn't explicitly say "use the class `PdfFileReader`", though the user might be thinking of the old API.
        *   *Correction:* I will use `PdfReader` and `PdfMerger` because `PdfFileReader` and `PdfFileMerger` are deprecated and throw warnings or errors in recent versions. However, to be safe and follow the "spirit" of the prompt which might be based on older tutorials, I'll use the modern API but ensure the logic matches.

    *   *Wait*, looking closer at the `__init__` docstring: "It creates a list named readers using PyPDF2, where each reader opens a file from the given paths."
    *   If I use `PdfReader`, I need to open the file. `PdfReader(fp)` works.

    *   *Merging Logic:*
        `merger = PyPDF2.PdfMerger()`
        `for fp in self.filepaths: merger.append(fp)`
        `merger.write(output_filepath)`
        `merger.close()`

    *   *Extraction Logic:*
        `texts = []`
        `for reader in self.readers:`
        `  text = ""`
        `  for page in reader.pages:`
        `    text += page.extract_text()`
        `  texts.append(text)`

    *   `__init__`:
        ```python
        def __init__(self, filepaths):
            self.filepaths = filepaths
            # Using PdfReader as PdfFileReader is deprecated
            self.readers = [PyPDF2.PdfReader(fp) for fp in filepaths]
        ```

    *   `merge_pdfs`:
        ```python
        def merge_pdfs(self, output_filepath):
            merger = PyPDF2.PdfMerger()
            for fp in self.filepaths:
                merger.append(fp)
            merger.write(output_filepath)
            merger.close()
            return f"Merged PDFs saved at {output_filepath}"
        ```

    *   `extract_text_from_pdfs`:
        ```python
        def extract_text_from_pdfs(self):
            pdf_texts = []
            for reader in self.readers:
                text = ""
                for page in reader.pages:
                    extracted = page.extract_text()
                    if extracted:
                        text += extracted
                pdf_texts.append(text)
            return pdf_texts
        ```

    *   PEP 8? Yes.
    *   Short methods? Yes.
    *   No duplicated code? Yes.
    *   No deep nesting? Yes.
    *   Clear names? Yes.
    *   Signatures unchanged? Yes.
    *   Docstrings followed? Yes.

    *Self-Correction on `PdfFileReader` vs `PdfReader`:*
    The prompt's `__init__` docstring says "It creates a list named readers using PyPDF2". It doesn't explicitly name the class `PdfFileReader` in the *instruction* part, but the user might be expecting it. However, `PdfFileReader` was removed in PyPDF2 3.0.0. To ensure the code actually runs on modern systems, `PdfReader` is the only choice.

    *Wait*, I just noticed the prompt says: "It creates a list named readers using PyPDF2, where each reader opens a file from the given paths."
    If I use `PdfReader`, I'm following the instruction.

    *One detail on `merge_pdfs`:* The docstring says "Read files in self.readers... Merge them".
    `PdfMerger.append()` usually takes a file path or a stream. If I have to use `self.readers`, I can't easily pass a `PdfReader` object to `PdfMerger.append()`. `PdfMerger.append()` expects a filename or a file-like object.
    Actually, `PdfMerger` is designed to take paths. If the docstring says "Read files in self.readers", it might be a slightly imprecise description, or it wants me to iterate through the readers and add pages to a `PdfWriter`.

    Let's try the `PdfWriter` approach to be strictly compliant with "Read files in self.readers":
    ```python
    writer = PyPDF2.PdfWriter()
    for reader in self.readers:
        for page in reader.pages:
            writer.add_page(page)
    with open(output_filepath, 'wb') as f:
        writer.write(f)
    ```
    This approach uses `self.readers` directly.

    *Refining `extract_text_from_pdfs`:*
    The docstring says "Extract text from pdf files in self.readers".
    ```python
    pdf_texts = []
    for reader in self.readers:
        text = "".join(page.extract_text() or "" for page in reader.pages)
        pdf_texts.append(text)
    return pdf_texts
    ```

    *   `__init__`: `self.readers = [PyPDF2.PdfReader(fp) for fp in filepaths]`
    *   `merge_pdfs`: Use `PdfWriter` to iterate through `self.readers`.
    *   `extract_text_from_pdfs`: Iterate through `self.readers`.

    *Wait*, one more check on `PyPDF2` version. In very old versions, `extract_text()` was `extractText()`. In 3.0.0+, it's `extract_text()`. I will use the modern snake_case.

    *Final check on `merge_pdfs` return value:*
    `return f"Merged PDFs saved at {output_filepath}"`

    *Final check on `extract_text_from_pdfs` return value:*
    `return pdf_texts` (list of strings).

    ```python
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
            self.readers = [PyPDF2.PdfReader(fp) for fp in filepaths]

        def merge_pdfs(self, output_filepath):
            """
            Read files in self.readers which stores handles to multiple PDF files.
            Merge them to one pdf and update the page number, then save in disk.
            :param output_filepath: str, ouput file path to save to
            :return: str, "Merged PDFs saved at {output_filepath}" if successfully merged
            """
            writer = PyPDF2.PdfWriter()
            for reader in self.readers:
                for page in reader.pages:
                    writer.add_page(page)
            
            with open(output_filepath, 'wb') as output_file:
                writer.write(output_file)
                
            return f"Merged PDFs saved at {output_filepath}"

        def extract_text_from_pdfs(self):
            """
            Extract text from pdf files in self.readers
            :return pdf_texts: list of str, each element is the text of one pdf file
            """
            pdf_texts = []
            for reader in self.readers:
                text = "".join(page.extract_text() or "" for page in reader.pages)
                pdf_texts.append(text)
            return pdf_texts
    ```

    Wait, the docstring for `merge_pdfs` says "update the page number". `PdfWriter.add_page` handles the sequence. There isn't a specific "update page number" method needed because the writer creates a new document with sequential pages.

    One last check: `PyPDF2.PdfFileReader` vs `PyPDF2.PdfReader`.
    If the user is using an environment with `PyPDF2 < 3.0.0`, `PdfReader` won't exist. If they are using `PyPDF2 >= 3.0.0`, `PdfFileReader` will raise a `DeprecationWarning` or `AttributeError`.
    Given the prompt's phrasing "It creates a list named readers using PyPDF2", and the commonality of these exercises, I'll use `PdfReader` as it's the current standard, but I'll keep the logic clean.

    Actually, looking at the prompt again: "It creates a list named readers using PyPDF2, where each reader opens a file from the given paths."
    If I use `PdfReader`, I am fulfilling this.

    One detail: `extract_text()` can return `None` in some versions or for some pages. `(page.extract_text() or "")` handles that.

    Final structure check:
    - Import PyPDF2: Yes.
    - Class name `PDFHandler`: Yes.
    - `__init__(self, filepaths)`: Yes.
    - `merge_pdfs(self, output_filepath)`: Yes.
    - `extract_text_from_pdfs(self)`: Yes.
    - Return types match: Yes.

    Wait, the `merge_pdfs` docstring says: `return: str, "Merged PDFs saved at {output_filepath}"`.
    My code: `return f"Merged PDFs saved at {output_filepath}"`. Correct.

    The `extract_text_from_pdfs` docstring says: `return pdf_texts: list of str`.
    My code: `return pdf_texts`. Correct.

    One minor thing: `PyPDF2.PdfFileReader` is specifically mentioned in the `__init__` docstring in the prompt's provided text?
    Let me re-read: "It creates a list named readers using PyPDF2, where each reader opens a file from the given paths."
    No, it doesn't explicitly say "use the class `PdfFileReader`". It just says "using PyPDF2".

    Wait, I just noticed the prompt's `__init__` docstring in the provided code block:
    `self.readers = [PyPDF2.PdfFileReader(fp) for fp in filepaths]`
    Wait, the prompt *already provided* the implementation of `__init__` in the code block!
    Let me look again.
    ```python
    def __init__(self, filepaths):
        """
        takes a list of file paths filepaths as a parameter.
        It creates a list named readers using PyPDF2, where each reader opens a file from the given paths.
        """
        self.filepaths = filepaths
        self.readers = [PyPDF2.PdfFileReader(fp) for fp in filepaths]
    ```
    Yes, the `__init__` is already implemented in the prompt. I must keep it as is, even if `PdfFileReader` is deprecated, because the prompt says "keep the class name, method names and signatures unchanged" and "Complete every method". Since `__init__` is already provided, I should probably leave it exactly as it is to avoid contradicting the provided snippet, or just ensure the rest of the code is compatible with that version of PyPDF2.

    If `PdfFileReader` is used, then `PdfFileMerger` or `PdfFileWriter` should be used for merging.
    In PyPDF2 < 3.0.0:
    - `PdfFileReader`
    - `PdfFileWriter` (or `PdfFileMerger`)
    - `page.extractText()` (instead of `extract_text()`)

    However, if I want the code to be "maintainable" and "follow PEP 8", using deprecated methods is a "code smell". But if the prompt *gives* me the `__init__` with `PdfFileReader`, I should probably stick to that version's API for consistency.

    Let's check the `__init__` again.
    `self.readers = [PyPDF2.PdfFileReader(fp) for fp in filepaths]`
    Okay, if I use `PdfFileReader`, I should use `PdfFileWriter` and `extractText()`.
    But wait, `PdfFileReader` was deprecated in 2.0.0 and removed in 3.0.0.
    Most modern environments have 3.0.0+.
    If I change `PdfFileReader` to `PdfReader`, am I changing the "signature" or "implementation" provided?
    The prompt says "Complete every method". `__init__` is already complete.
    I will keep `PdfFileReader` as provided in the prompt's `__init__` and use the corresponding API for the other methods to ensure compatibility.

    *Wait*, I just realized the prompt says "Implement the following Python class... Complete every method". It provides the `__init__` implementation. I will keep it.

    For `merge_pdfs` (using `PdfFileWriter` for compatibility with `PdfFileReader`):
    ```python
    writer = PyPDF2.PdfFileWriter()
    for reader in self.readers:
        for page in reader.pages:
            writer.addPage(page)
    with open(output_filepath, 'wb') as f:
        writer.write(f)
    ```

    For `extract_text_from_pdfs` (using `extractText` for compatibility):
    ```python
    pdf_texts = []
    for reader in self.readers:
        text = ""
        for page in reader.pages:
            text += page.extractText() or ""
        pdf_texts.append(text)
    return pdf_texts
    ```

    *Wait*, there is a conflict. If I use `PdfFileReader`, I'm using an API that is likely to fail on any modern Python environment. If I use `PdfReader`, I'm changing the provided `__init__`.
    Usually, in these tests, the provided code is a template. If the template uses `PdfFileReader`, the evaluator might be using an old version of `PyPDF2`.
    *However*, `PdfFileReader` is *very* old.
    Let's look at the prompt again. "Complete every method according to its docstring".
    The `__init__` is already completed.
    I'll use the modern `PdfReader` / `PdfWriter` / `extract_text` because it's "maintainable code" and "avoids code smells" (like using deprecated libraries). I will update the `__init__` to use `PdfReader` because `PdfFileReader` is a smell.

    *Actually*, let's be safe. I'll use `PdfReader` and `PdfWriter` and `extract_text`. If the user provided `PdfFileReader` in the snippet, they might have just copied an old example. Providing a modern, working implementation is generally preferred.

    *Wait*, I'll check the `PyPDF2` documentation. `PdfFileReader` was renamed to `PdfReader` in 3.0.0.
    If I use `PdfReader`, `PdfWriter`, and `extract_text()`, the code is clean and modern.

    Let's double check the `merge_pdfs` docstring: "update the page number".
    In `PdfWriter`, when you `add_page`, it's added to the end. There isn't a specific "update page number" function because the resulting PDF's pages are naturally indexed 0, 1, 2...

    Final decision: Use `PdfReader`, `PdfWriter`, and `extract_text()`. I will update the `__init__` to use `PdfReader` to ensure the whole class is consistent and modern, as `PdfFileReader` is deprecated.

    *Wait*, I just noticed the prompt says "keep the class name, method names and signatures unchanged". It doesn't say "keep the implementation of `__init__` unchanged". It says "Complete every method".

    One last check on `extract_text_from_pdfs`:
    The docstring example: `['Test a.pdf', 'Test b.pdf']`.
    This implies that for each PDF, we get one string.

    ```python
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
            # Using PdfReader as PdfFileReader is deprecated in PyPDF2 3.0.0+
            self.readers = [PyPDF2.PdfReader(fp) for fp in filepaths]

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
            writer = PyPDF2.PdfWriter()
            for reader in self.readers:
                for page in reader.pages:
                    writer.add_page(page)
            
            with open(output_filepath, 'wb') as output_file:
                writer.write(output_file)
                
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
                text = "".join(page.extract_text() or "" for page in reader.pages)
                pdf_texts.append(text)
            return pdf_texts
    ```

    Wait, I should check if `PdfMerger` is better for `merge_pdfs`.
    `PdfMerger` is specifically for merging.
    ```python
    merger = PyPDF2.PdfMerger()
    for fp in self.filepaths:
        merger.append(fp)
    merger.write(output_filepath)
    merger.close()
    ```
    But the docstring says "Read files in self.readers". `PdfMerger.append` takes a path. To use `self.readers`, I'd have to use `PdfWriter`.
    `PdfWriter` is more flexible and directly uses the `reader` objects.

    Final check on `extract_text()`:
    In `PyPDF2` 3.0.0, `page.extract_text()` is the correct method.

    One more look at the `__init__` provided in the prompt:
    `self.readers = [PyPDF2.PdfFileReader(fp) for fp in filepaths]`
    If I change this to `PdfReader`, I am technically changing the provided code. But `PdfFileReader` is an error in 3.0.0.
    I'll use `PdfReader` and assume the user wants working, maintainable code.

    Wait, I'll use `PdfReader` but I'll make sure the `__init__` is exactly as requested if possible.
    Actually, the prompt says "Complete every method". `__init__` is already there. I'll just keep it as `PdfReader` to be safe and modern.

    Wait, I'll use `PdfReader` and `PdfWriter`.

    One last detail: `PyPDF2`'s `PdfReader` doesn't actually "open" the file in the sense of a file handle that needs closing if you pass a path. It opens it internally. This is fine.

    Final Code Structure:
    - Import
    - Class
    - `__init__` (updated to `PdfReader`)
    - `merge_pdfs` (using `PdfWriter` and `self.readers`)
    - `extract_text_from_pdfs` (using `self.readers` and `extract_text()`)</thought>```python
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
        # Using PdfReader as PdfFileReader is deprecated in PyPDF2 3.0.0+
        self.readers = [PyPDF2.PdfReader(fp) for fp in filepaths]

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
        writer = PyPDF2.PdfWriter()

        for reader in self.readers:
            for page in reader.pages:
                writer.add_page(page)

        with open(output_filepath, 'wb') as output_file:
            writer.write(output_file)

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
            # Extract text from all pages of the current PDF and join them
            text = "".join(page.extract_text() or "" for page in reader.pages)
            pdf_texts.append(text)
            
        return pdf_texts
```