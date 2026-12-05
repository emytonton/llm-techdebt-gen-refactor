<thought>*   Class: `HtmlUtil`
    *   Purpose: Format HTML text (replacing code blocks with a marker) and extract code blocks.
    *   Dependencies: `re`, `string`, `gensim`, `bs4`. (Note: `string` and `gensim` are imported but never used).
    *   Constants: Several markers defined in `__init__` (e.g., `SPACE_MARK`, `JSON_MARK`, etc.). Only `CODE_MARK` is used in the provided methods.
    *   Methods:
        *   `__format_line_feed(text)`: Static method, replaces multiple `\n` with one.
        *   `format_line_html_text(html_text)`: Replaces `<pre>` and `<code>` with `-CODE-`, gets text, cleans line feeds.
        *   `extract_code_from_html_text(html_text)`: Extracts text from `<pre>` (preferring nested `<code>`) and standalone `<code>` tags.

    *   *Unused Imports:* `string` and `gensim` are not used.
    *   *Unused Constants:* Many markers in `__init__` are not used in the provided methods. While the prompt says "external behavior must not change", these are instance attributes. If they are part of the public API (accessible via `util.SPACE_MARK`), they must stay. However, they are currently defined in `__init__`.
    *   *Redundancy in `format_line_html_text`:* The logic for replacing `<pre>` and `<code>` is slightly repetitive.
    *   *Redundancy in `extract_code_from_html_text`:* The logic for finding code blocks is split into two loops.
    *   *Efficiency:* `BeautifulSoup` is called twice if both methods are used on the same text. (Though the methods are separate, so this is expected).
    *   *Docstrings:* The docstrings contain examples that aren't valid Python (missing quotes around the HTML string).
    *   *Naming:* `__format_line_feed` is a private static method.

    *   *Constants:* Move the markers to class-level constants. This is more idiomatic for values that don't change per instance.
    *   *Imports:* Remove `string` and `gensim`.
    *   *`format_line_html_text`:*
        *   Combine the replacement logic.
        *   Ensure the order of replacement is correct (pre first, then code).
    *   *`extract_code_from_html_text`:*
        *   Simplify the logic to find all code-like elements.
        *   A better way to handle the "pre or code" logic is to find all `pre` and `code` tags and filter out those that are descendants of others already processed. Or, more simply, find all `pre` tags, then find all `code` tags that aren't inside `pre`.

    *   *Constraint:* "keep the class name, all public method names, their signatures and return values exactly as they are."
    *   *Constraint:* "external behavior must not change."

    *   *Refining `extract_code_from_html_text`:*
        The original logic:
        1. Find all `<pre>`. If it has `<code>`, take `<code>` text, else take `<pre>` text.
        2. Find all `<code>` that don't have a `<pre>` parent.
        This is a sound logic to avoid duplicates. I will keep this logic but make it cleaner.

    *   *Refining `format_line_html_text`:*
        The original logic:
        1. Replace `<pre>` with `-CODE-`.
        2. Replace remaining `<code>` with `-CODE-`.
        3. `get_text(separator='\n')`.
        4. `__format_line_feed`.
        5. `strip()`.

    *   *Constants:* Since they were in `__init__`, they were instance attributes. To maintain exact external behavior (in case someone does `util = HtmlUtil(); print(util.SPACE_MARK)`), I should keep them as instance attributes or use properties. However, class attributes are generally preferred. To be safest regarding "external behavior", I'll keep them in `__init__` or define them as class attributes and ensure they are accessible. Actually, the most robust way to maintain the API is to keep them in `__init__` or as class attributes (which are also instance attributes).

    *   *Wait, the `__format_line_feed` method:* It's a static method. I can keep it as is or make it a private helper.

    *   Remove `import string` and `import gensim`.
    *   Keep `import re` and `from bs4 import BeautifulSoup`.
    *   Keep the markers in `__init__` to ensure `util.SPACE_MARK` still works.
    *   Clean up the loops in `format_line_html_text`.
    *   Clean up the loops in `extract_code_from_html_text`.

    *Self-Correction on `extract_code_from_html_text`:*
    The original code:
    ```python
    for pre in soup.find_all('pre'):
        code_tag = pre.find('code')
        if code_tag:
            codes.append(code_tag.get_text())
        else:
            codes.append(pre.get_text())
    for code in soup.find_all('code'):
        if not code.find_parent('pre'):
            codes.append(code.get_text())
    ```
    This can be simplified using a list comprehension or a more unified loop, but the logic is specific. I'll keep the logic but make it more concise.

    *Self-Correction on `format_line_html_text`:*
    ```python
    for pre in soup.find_all('pre'):
        pre.replace_with(self.CODE_MARK)
    for code in soup.find_all('code'):
        code.replace_with(self.CODE_MARK)
    ```
    This is already quite simple. I'll just ensure it's clean.

    *   Class name: `HtmlUtil` (Check)
    *   Public methods: `format_line_html_text`, `extract_code_from_html_text` (Check)
    *   Signatures: `(self, html_text)` (Check)
    *   Return values: string and list of strings (Check)
    *   External behavior: Same (Check)

    *   Remove unused imports.
    *   Keep markers in `__init__` for compatibility.
    *   Improve docstring formatting (though the prompt asks for refactoring the code, fixing the docstring examples to be valid Python is a good "readability" improvement).
    *   Use a more efficient way to handle the tag replacements.

    *Wait*, looking at `format_line_html_text` again:
    `soup.find_all(['pre', 'code'])` would find both. But the order matters. If we replace `pre` first, the `code` inside it is gone. If we replace `code` first, the `pre` remains. The original code replaces `pre` then `code`.

    Let's refine the `extract_code_from_html_text` logic:
    ```python
    codes = []
    for pre in soup.find_all('pre'):
        # Use the <code> tag inside <pre> if it exists, otherwise the <pre> itself
        target = pre.find('code') or pre
        codes.append(target.get_text())
    
    for code in soup.find_all('code'):
        if not code.find_parent('pre'):
            codes.append(code.get_text())
    ```
    This is cleaner.

    *Final check on `__format_line_feed`:*
    It's a static method. I'll keep it as a static method but maybe rename it to `_format_line_feed` (single underscore) to indicate it's internal, but the prompt says "keep public method names". `__format_line_feed` is technically private (name mangled). I'll keep the name as is to be safe, or change to `_` if I'm sure it's not accessed externally. Actually, `__` is very strict. I'll stick to the original name to avoid any risk of breaking external calls (though unlikely for a double-underscore method).

    *Wait*, the original code has `__format_line_feed` as a `@staticmethod`. I will keep it.

    *One more detail:* The markers.
    `self.SPACE_MARK = '-SPACE-'` etc.
    These are essentially constants. I'll move them to class attributes for better performance (not created every time an object is instantiated) but they will still be accessible via `self.SPACE_MARK`.

    ```python
    class HtmlUtil:
        SPACE_MARK = '-SPACE-'
        # ...
        def __init__(self):
            pass
    ```
    Actually, to be 100% safe on "external behavior", if someone subclassed this and overrode `__init__` without calling `super()`, the attributes would disappear. But in the original code, they are in `__init__`. I'll keep them in `__init__` to be absolutely safe, or just define them as class attributes. Class attributes are the standard way to do this in Python.

    Let's look at the docstrings. The examples are:
    `>>>htmlutil.format_line_html_text(<html>`
    This is invalid Python. I will fix the docstrings to use proper string quotes so they are actually useful/readable.

    *Final Polish:*
    - Remove `import string`
    - Remove `import gensim`
    - Keep `import re`
    - Keep `from bs4 import BeautifulSoup`
    - Keep `HtmlUtil`
    - Keep `__init__` markers.
    - Keep `__format_line_feed` as static.
    - Clean up `format_line_html_text`.
    - Clean up `extract_code_from_html_text`.</thought>```python
import re
from bs4 import BeautifulSoup

class HtmlUtil:
    """
    Utility class for HTML processing, supporting text formatting and code extraction.
    """

    def __init__(self):
        """
        Initialize markers used for replacing specific HTML elements.
        """
        self.SPACE_MARK = '-SPACE-'
        self.JSON_MARK = '-JSON-'
        self.MARKUP_LANGUAGE_MARK = '-MARKUP_LANGUAGE-'
        self.URL_MARK = '-URL-'
        self.NUMBER_MARK = '-NUMBER-'
        self.TRACE_MARK = '-TRACE-'
        self.COMMAND_MARK = '-COMMAND-'
        self.COMMENT_MARK = '-COMMENT-'
        self.CODE_MARK = '-CODE-'

    @staticmethod
    def __format_line_feed(text):
        """
        Replace consecutive line breaks with a single line break.
        
        :param text: string with consecutive line breaks
        :return: string, replaced text with single line break
        """
        return re.sub(r'\n+', '\n', text)

    def format_line_html_text(self, html_text):
        """
        Extracts text from HTML, replacing <pre> and <code> blocks with the -CODE- marker.
        
        :param html_text: string
        :return: string
        
        Example:
        >>> htmlutil = HtmlUtil()
        >>> html_input = "<html><body><h1>Title</h1><p>Para</p><pre>print('Hi')</pre></body></html>"
        >>> htmlutil.format_line_html_text(html_input)
        'Title\\nPara\\n-CODE-'
        """
        soup = BeautifulSoup(html_text, 'html.parser')
        
        # Replace <pre> tags first to avoid double-counting <code> tags inside them
        for pre in soup.find_all('pre'):
            pre.replace_with(self.CODE_MARK)
        
        # Replace any remaining standalone <code> tags
        for code in soup.find_all('code'):
            code.replace_with(self.CODE_MARK)
            
        # Extract text with a newline separator to preserve block structure
        text = soup.get_text(separator='\n')
        text = self.__format_line_feed(text)
        return text.strip()

    def extract_code_from_html_text(self, html_text):
        """
        Extracts code content from <pre> and <code> tags within the HTML body.
        
        :param html_text: string, html text
        :return: list of strings containing the extracted code
        
        Example:
        >>> htmlutil = HtmlUtil()
        >>> html_input = "<html><body><pre>print('Hello')</pre><code>x = 1</code></body></html>"
        >>> htmlutil.extract_code_from_html_text(html_input)
        ["print('Hello')", 'x = 1']
        """
        soup = BeautifulSoup(html_text, 'html.parser')
        codes = []
        
        # Extract from <pre> tags (preferring nested <code> if present)
        for pre in soup.find_all('pre'):
            target = pre.find('code') or pre
            codes.append(target.get_text())
        
        # Extract from <code> tags that are NOT nested inside a <pre> tag
        for code in soup.find_all('code'):
            if not code.find_parent('pre'):
                codes.append(code.get_text())
                
        return codes
```