<thought>*   Class name: `HtmlUtil`
    *   Imports: `re`, `string`, `gensim`, `BeautifulSoup` (from `bs4`).
    *   Methods to implement:
        *   `__init__`: Initialize specific marks (already provided in the prompt).
        *   `__format_line_feed(text)`: Replace consecutive line breaks with a single line break.
        *   `format_line_html_text(html_text)`: Remove HTML tags, replace code blocks (`<pre>` or `<code>`) with `-CODE-`, and clean up the text.
        *   `extract_code_from_html_text(html_text)`: Extract the content of `<pre>` or `<code>` tags into a list.

    *   `__format_line_feed(text)`:
        *   Input: `text` (string).
        *   Logic: Use regex to find `\n+` and replace with `\n`.
        *   Return: Modified string.

    *   `format_line_html_text(html_text)`:
        *   Input: `html_text` (string).
        *   Logic:
            1.  Use `BeautifulSoup` to parse the HTML.
            2.  Identify code blocks. Usually, code is inside `<pre>` or `<code>`.
            3.  The goal is to replace these blocks with `-CODE-` and keep the rest of the text.
            4.  Wait, the docstring example shows:
                `<h1>Title</h1>` -> `Title`
                `<p>This is a paragraph.</p>` -> `This is a paragraph.`
                `<pre>...</pre>` -> `-CODE-`
            5.  Approach:
                *   Iterate through the elements.
                *   If an element is `<pre>` or `<code>`, replace its content with `-CODE-`.
                *   Then get the text of the whole body.
                *   Clean up whitespace/line feeds using `__format_line_feed`.
            6.  Refined Approach:
                *   Parse with `BeautifulSoup`.
                *   Find all `<pre>` and `<code>` tags.
                *   Replace them with a temporary string or a specific marker.
                *   Actually, a better way:
                    *   Find all `<pre>` and `<code>` tags.
                    *   Replace the tag itself with a string `-CODE-`.
                    *   Get the text of the document.
                    *   Since `BeautifulSoup`'s `.text` or `.get_text()` concatenates, we need to be careful about spacing.
                    *   Let's try:
                        ```python
                        soup = BeautifulSoup(html_text, 'html.parser')
                        for code_tag in soup.find_all(['pre', 'code']):
                            code_tag.replace_with(self.CODE_MARK)
                        text = soup.get_text()
                        # Clean up whitespace
                        ```
                *   Looking at the example output:
                    `Title`
                    `This is a paragraph.`
                    `-CODE-`
                    `Another paragraph.`
                    `-CODE-`
                    This suggests that each block element (h1, p, pre) should probably be on its own line or handled such that the structure is preserved.
                *   Let's refine:
                    1. Parse HTML.
                    2. Find all `<pre>` and `<code>` tags.
                    3. Replace them with `self.CODE_MARK`.
                    4. Get text.
                    5. Use `__format_line_feed` to clean up.
                    6. Strip leading/trailing whitespace.

    *   `extract_code_from_html_text(html_text)`:
        *   Input: `html_text` (string).
        *   Logic:
            1. Parse with `BeautifulSoup`.
            2. Find all `<pre>` tags. If a `<pre>` contains a `<code>` tag, we should probably take the `<code>` content or the `<pre>` content.
            3. The example shows: `<pre>print('Hello, world!')</pre>` -> `"print('Hello, world!')"` and `<pre><code>...</code></pre>` -> the content of the code tag.
            4. To avoid duplicates (since `find_all(['pre', 'code'])` would find both the `<pre>` and the `<code>` inside it), we should handle the nesting.
            5. Strategy:
                *   Find all `<pre>` tags.
                *   For each `<pre>`, check if it has a `<code>` child.
                *   If yes, take `code.text`. If no, take `pre.text`.
                *   Wait, what if there are `<code>` tags *not* inside `<pre>`? The docstring says "extract codes from the html body". Usually, this means both.
                *   Better strategy:
                    *   Find all `<pre>` tags.
                    *   Find all `<code>` tags that are *not* descendants of a `<pre>` tag.
                    *   Or simply: find all `<pre>` tags, and for each, if it contains `<code>`, use that. Then find all `<code>` tags that are not inside `<pre>`.
                    *   Actually, the simplest way to match the example:
                        Find all `<pre>` tags. If a `<pre>` contains a `<code>`, use the `<code>` text. Otherwise, use the `<pre>` text.
                        Wait, the example:
                        `<pre>print('Hello, world!')</pre>` -> `print('Hello, world!')`
                        `<pre><code>for i in range(5):\n    print(i)</code></pre>` -> `for i in range(5):\n    print(i)`
                        This suggests we look for `<pre>` tags first.

    *   `__format_line_feed`:
        ```python
        @staticmethod
        def __format_line_feed(text):
            return re.sub(r'\n+', '\n', text)
        ```

    *   `format_line_html_text`:
        ```python
        def format_line_html_text(self, html_text):
            soup = BeautifulSoup(html_text, 'html.parser')
            # We need to handle the case where <code> is inside <pre>
            # To avoid double marking, we can find all <pre> and <code>
            # and replace them.
            # But if we replace <pre> first, the <code> inside is gone.
            # If we replace <code> first, the <pre> remains.
            
            # Let's find all <pre> tags and replace them with -CODE-
            # Then find all remaining <code> tags and replace them with -CODE-
            for pre in soup.find_all('pre'):
                pre.replace_with(self.CODE_MARK)
            for code in soup.find_all('code'):
                code.replace_with(self.CODE_MARK)
            
            text = soup.get_text()
            # The example output shows lines. get_text() might squash them.
            # Let's try to get text with a separator.
            # Actually, the example output looks like it's just the text content.
            # Let's use get_text(separator='\n') to preserve line breaks between blocks.
            text = soup.get_text(separator='\n')
            text = self.__format_line_feed(text)
            return text.strip()
        ```

    *   `extract_code_from_html_text`:
        ```python
        def extract_code_from_html_text(self, html_text):
            soup = BeautifulSoup(html_text, 'html.parser')
            codes = []
            # Find all <pre> tags.
            for pre in soup.find_all('pre'):
                code_tag = pre.find('code')
                if code_tag:
                    codes.append(code_tag.get_text())
                else:
                    codes.append(pre.get_text())
            # Also find <code> tags that are NOT inside <pre>
            for code in soup.find_all('code'):
                if not code.find_parent('pre'):
                    codes.append(code.get_text())
            return codes
        ```

    *   `format_line_html_text` example:
        Input:
        ```html
        <html>
        <body>
            <h1>Title</h1>
            <p>This is a paragraph.</p>
            <pre>print('Hello, world!')</pre>
            <p>Another paragraph.</p>
            <pre><code>for i in range(5):
            print(i)</code></pre>
        </body>
        </html>
        ```
        Processing:
        1. `<pre>` tags replaced by `-CODE-`.
        2. `<h1>Title</h1>` -> `Title`
        3. `<p>This is a paragraph.</p>` -> `This is a paragraph.`
        4. `<pre>...</pre>` -> `-CODE-`
        5. `<p>Another paragraph.</p>` -> `Another paragraph.`
        6. `<pre>...</pre>` -> `-CODE-`
        Result:
        `Title\nThis is a paragraph.\n-CODE-\nAnother paragraph.\n-CODE-`
        This matches the docstring.

    *   `extract_code_from_html_text` example:
        Input: same.
        1. First `<pre>`: no `<code>` child. Text: `print('Hello, world!')`.
        2. Second `<pre>`: has `<code>` child. Text: `for i in range(5):\n    print(i)`.
        Result: `["print('Hello, world!')", 'for i in range(5):\n    print(i)']`.
        This matches the docstring.

    *   `gensim` is imported but not used. I must keep the import as requested.
    *   `string` is imported but not used. I must keep the import as requested.
    *   `re` is used for `__format_line_feed`.
    *   `BeautifulSoup` is used for parsing.

    *   `__format_line_feed` is a `@staticmethod`.
    *   `format_line_html_text` and `extract_code_from_html_text` are instance methods.
    *   `self.CODE_MARK` is used.

    Wait, in `format_line_html_text`, if I use `soup.get_text(separator='\n')`, I might get extra newlines.
    Example:
    `<h1>Title</h1>` -> `Title\n`
    `<p>Para</p>` -> `Para\n`
    `-CODE-` -> `-CODE-\n`
    Then `__format_line_feed` will collapse `\n\n` to `\n`.
    Let's double check the `get_text` behavior.
    `soup.get_text(separator='\n')` puts the separator between all elements.
    If the HTML is:
    `<h1>Title</h1>\n<p>Para</p>`
    `get_text(separator='\n')` might produce `Title\n\nPara`.
    `__format_line_feed` will turn `\n\n` into `\n`.
    This seems correct.

    One detail: `extract_code_from_html_text` should return the exact text inside the code tags. `get_text()` is appropriate.

    *   `__format_line_feed`: `re.sub(r'\n+', '\n', text)`
    *   `format_line_html_text`:
        ```python
        soup = BeautifulSoup(html_text, 'html.parser')
        for pre in soup.find_all('pre'):
            pre.replace_with(self.CODE_MARK)
        for code in soup.find_all('code'):
            code.replace_with(self.CODE_MARK)
        text = soup.get_text(separator='\n')
        text = self.__format_line_feed(text)
        return text.strip()
        ```
    *   `extract_code_from_html_text`:
        ```python
        soup = BeautifulSoup(html_text, 'html.parser')
        codes = []
        for pre in soup.find_all('pre'):
            code_tag = pre.find('code')
            if code_tag:
                codes.append(code_tag.get_text())
            else:
                codes.append(pre.get_text())
        for code in soup.find_all('code'):
            if not code.find_parent('pre'):
                codes.append(code.get_text())
        return codes
        ```

    Wait, looking at the `format_line_html_text` docstring example again:
    ```python
    >>>htmlutil.format_line_html_text(<html>
    >>> <body>
    >>>    <h1>Title</h1>
    >>>    <p>This is a paragraph.</p>
    >>>    <pre>print('Hello, world!')</pre>
    >>>    <p>Another paragraph.</p>
    >>>    <pre><code>for i in range(5):
    >>>    print(i)</code></pre>
    >>>    </body>
    >>>    </html>)
    Title
    This is a paragraph.
    -CODE-
    Another paragraph.
    -CODE-
    ```
    The input is passed as a string (though the docstring doesn't show quotes, it's implied).
    The output is a string.

    One more check on `extract_code_from_html_text`:
    The example output is `["print('Hello, world!')", 'for i in range(5):\n                print(i)']`.
    The indentation in the second string `\n                print(i)` suggests that the whitespace inside the `<code>` tag is preserved. `get_text()` does preserve whitespace.

    Final check on `format_line_html_text`:
    If I replace `<pre>` with `-CODE-`, and then replace `<code>` with `-CODE-`, but the `<code>` was *inside* the `<pre>`, the `<code>` is already gone because the `<pre>` was replaced. This is correct.

    Wait, what if there is a `<code>` tag *not* inside a `<pre>`?
    The current logic:
    1. Replace all `<pre>` with `-CODE-`.
    2. Replace all remaining `<code>` with `-CODE-`.
    This handles both cases.

    What if there is a `<code>` inside a `<pre>`?
    1. `<pre><code>...</code></pre>`
    2. `pre.replace_with('-CODE-')` -> the whole thing becomes `-CODE-`.
    3. `soup.find_all('code')` will no longer find that `<code>` tag.
    This is correct.

    What if there is a `<code>` but no `<pre>`?
    1. `<code>...</code>`
    2. `soup.find_all('pre')` finds nothing.
    3. `soup.find_all('code')` finds it and replaces it with `-CODE-`.
    This is also correct.

    One final detail: `BeautifulSoup` requires a parser. `'html.parser'` is built-in.

    ```python
    import re
    import string
    import gensim
    from bs4 import BeautifulSoup

    class HtmlUtil:
        def __init__(self):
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
            return re.sub(r'\n+', '\n', text)

        def format_line_html_text(self, html_text):
            soup = BeautifulSoup(html_text, 'html.parser')
            for pre in soup.find_all('pre'):
                pre.replace_with(self.CODE_MARK)
            for code in soup.find_all('code'):
                code.replace_with(self.CODE_MARK)
            text = soup.get_text(separator='\n')
            text = self.__format_line_feed(text)
            return text.strip()

        def extract_code_from_html_text(self, html_text):
            soup = BeautifulSoup(html_text, 'html.parser')
            codes = []
            for pre in soup.find_all('pre'):
                code_tag = pre.find('code')
                if code_tag:
                    codes.append(code_tag.get_text())
                else:
                    codes.append(pre.get_text())
            for code in soup.find_all('code'):
                if not code.find_parent('pre'):
                    codes.append(code.get_text())
            return codes
    ```

    Wait, I should check if `gensim` or `string` are actually needed. The prompt says "Complete every method... and keep the class name, method names and signatures unchanged." and "Return only the complete Python code of the class, including the import statements". It doesn't say I can remove unused imports. I will keep them.

    One last check on `format_line_html_text` output.
    If the HTML is:
    `<h1>Title</h1><p>Para</p>`
    `get_text(separator='\n')` -> `Title\nPara`
    If the HTML is:
    `<h1>Title</h1>\n<p>Para</p>`
    `get_text(separator='\n')` -> `Title\n\nPara`
    `__format_line_feed` -> `Title\nPara`
    This seems robust.

    Wait, the docstring example for `format_line_html_text` shows:
    ```python
    >>>htmlutil.format_line_html_text(<html>
    >>> <body>
    >>>    <h1>Title</h1>
    >>>    <p>This is a paragraph.</p>
    >>>    <pre>print('Hello, world!')</pre>
    >>>    <p>Another paragraph.</p>
    >>>    <pre><code>for i in range(5):
    >>>    print(i)</code></pre>
    >>>    </body>
    >>>    </html>)
    Title
    This is a paragraph.
    -CODE-
    Another paragraph.
    -CODE-
    ```
    The input is not wrapped in quotes in the docstring, but it's clearly meant to be a string. The output is also not wrapped in quotes, but it's a multi-line string.

    One more thing: `extract_code_from_html_text` example:
    `["print('Hello, world!')", 'for i in range(5):\n                print(i)']`
    The second element has a lot of spaces. This is because the `<code>` tag in the example is indented. `get_text()` will preserve that.

    Final check on `__format_line_feed`:
    `re.sub(r'\n+', '\n', text)` replaces one or more newlines with a single newline. This is exactly what "Replace consecutive line breaks with a single line break" means.

    Wait, I just noticed the `extract_code_from_html_text` example input:
    ```python
    >>>htmlutil.extract_code_from_html_text(<html>
    >>> <body>
    >>>    <h1>Title</h1>
    >>>    <p>This is a paragraph.</p>
    >>>    <pre>print('Hello, world!')</pre>
    >>>    <p>Another paragraph.</p>
    >>>    <pre><code>for i in range(5):
    >>>    print(i)</code></pre>
    >>>    </body>
    >>>    </html>)
    ```
    The `print(i)` line is indented.
    In the output: `'for i in range(5):\n                print(i)'`
    The indentation is preserved. `get_text()` does this.

    One detail: `BeautifulSoup(html_text, 'html.parser')`. If `html_text` is `None`, this will fail. But the docstring says `html_text: string`.

    Is there any other way `format_line_html_text` could be implemented?
    If I use `soup.get_text()`, it might merge `Title` and `This is a paragraph.` into `TitleThis is a paragraph.`.
    Using `separator='\n'` is safer.

    Let's double check the `replace_with` method.
    `pre.replace_with(self.CODE_MARK)` replaces the tag and its contents with the string. This is exactly what we want.

    Final structure:
    ```python
    import re
    import string
    import gensim
    from bs4 import BeautifulSoup

    class HtmlUtil:
        def __init__(self):
            # ... marks ...
        @staticmethod
        def __format_line_feed(text):
            # ... regex ...
        def format_line_html_text(self, html_text):
            # ... soup, replace, get_text, format_line_feed ...
        def extract_code_from_html_text(self, html_text):
            # ... soup, find pre/code, append ...
    ```
    This looks solid.</thought>```python
import re
import string
import gensim
from bs4 import BeautifulSoup

class HtmlUtil:
    """
    This is a class as util for html, supporting for formatting and extracting code from HTML text, including cleaning up the text and converting certain elements into specific marks.
    """

    def __init__(self):
        """
        Initialize a series of labels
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
        Replace consecutive line breaks with a single line break
        :param text: string with consecutive line breaks
        :return:string, replaced text with single line break
        """
        return re.sub(r'\n+', '\n', text)

    def format_line_html_text(self, html_text):
        """
        get the html text without the code, and add the code tag -CODE- where the code is
        :param html_text:string
        :return:string
        >>>htmlutil = HtmlUtil()
        >>>htmlutil.format_line_html_text(<html>
        >>> <body>
        >>>    <h1>Title</h1>
        >>>    <p>This is a paragraph.</p>
        >>>    <pre>print('Hello, world!')</pre>
        >>>    <p>Another paragraph.</p>
        >>>    <pre><code>for i in range(5):
        >>>    print(i)</code></pre>
        >>>    </body>
        >>>    </html>)
        Title
        This is a paragraph.
        -CODE-
        Another paragraph.
        -CODE-
        """
        soup = BeautifulSoup(html_text, 'html.parser')
        
        # Replace <pre> tags first to avoid double-counting <code> tags inside them
        for pre in soup.find_all('pre'):
            pre.replace_with(self.CODE_MARK)
        
        # Replace any remaining <code> tags
        for code in soup.find_all('code'):
            code.replace_with(self.CODE_MARK)
            
        # Extract text with a newline separator to preserve block structure
        text = soup.get_text(separator='\n')
        # Clean up consecutive line breaks
        text = self.__format_line_feed(text)
        return text.strip()

    def extract_code_from_html_text(self, html_text):
        """
        extract codes from the html body
        :param html_text: string, html text
        :return: the list of code
        >>>htmlutil = HtmlUtil()
        >>>htmlutil.extract_code_from_html_text(<html>
        >>> <body>
        >>>    <h1>Title</h1>
        >>>    <p>This is a paragraph.</p>
        >>>    <pre>print('Hello, world!')</pre>
        >>>    <p>Another paragraph.</p>
        >>>    <pre><code>for i in range(5):
        >>>    print(i)</code></pre>
        >>>    </body>
        >>>    </html>)
        ["print('Hello, world!')", 'for i in range(5):\n                print(i)']
        """
        soup = BeautifulSoup(html_text, 'html.parser')
        codes = []
        
        # Find all <pre> tags and extract their content (preferring <code> if present)
        for pre in soup.find_all('pre'):
            code_tag = pre.find('code')
            if code_tag:
                codes.append(code_tag.get_text())
            else:
                codes.append(pre.get_text())
        
        # Find all <code> tags that are NOT nested inside a <pre> tag
        for code in soup.find_all('code'):
            if not code.find_parent('pre'):
                codes.append(code.get_text())
                
        return codes
```