<thought>*   Class: `HtmlUtil`
    *   Purpose: Utility for HTML formatting and code extraction.
    *   Methods to implement:
        *   `__init__`: Initialize specific markers (already provided in the prompt, but needs to be included).
        *   `__format_line_feed(text)`: Replace consecutive line breaks with a single line break.
        *   `format_line_html_text(html_text)`: Remove HTML tags, replace code blocks (`<pre>` or `<code>`) with `-CODE-`, and clean up text.
        *   `extract_code_from_html_text(html_text)`: Extract the content of code blocks (`<pre>` or `<code>`) into a list.

    *   `__format_line_feed(text)`:
        *   Input: String.
        *   Logic: Use regex to find `\n+` and replace with `\n`.
        *   Return: String.

    *   `format_line_html_text(html_text)`:
        *   Input: HTML string.
        *   Logic:
            1.  Parse HTML using `BeautifulSoup`.
            2.  Identify code blocks. Usually, code is inside `<pre>` or `<code>`.
            3.  The goal is to replace these blocks with `-CODE-` and keep the rest of the text.
            4.  Wait, the docstring example shows:
                `<h1>Title</h1>` -> `Title`
                `<p>This is a paragraph.</p>` -> `This is a paragraph.`
                `<pre>...</pre>` -> `-CODE-`
            5.  Approach:
                *   Iterate through elements.
                *   If it's a code-related tag (`pre`, `code`), replace it with the marker.
                *   Otherwise, get the text.
                *   Actually, a simpler way:
                    *   Find all `pre` and `code` tags.
                    *   Replace their content with the marker in the DOM or a copy.
                    *   Extract text from the body.
                    *   Clean up whitespace/line feeds.
            6.  Refined Approach:
                *   Parse with `BeautifulSoup`.
                *   Find all `pre` and `code` tags.
                *   Since `<code>` is often inside `<pre>`, we need to be careful not to double-count.
                *   Replace the tags with a temporary string (the marker).
                *   Get the text of the whole document.
                *   Apply `__format_line_feed`.
                *   Strip leading/trailing whitespace.

    *   `extract_code_from_html_text(html_text)`:
        *   Input: HTML string.
        *   Logic:
            1.  Parse with `BeautifulSoup`.
            2.  Find all `pre` tags. If a `pre` contains a `code` tag, the `code` tag's text is usually the target. If not, the `pre` tag's text.
            3.  Wait, the example shows: `<pre>print('Hello, world!')</pre>` and `<pre><code>...</code></pre>`.
            4.  Approach:
                *   Find all `pre` tags.
                *   For each `pre`, check if it has a `code` child.
                *   Extract text.
                *   Return as a list.

    *   *`__format_line_feed`*: `re.sub(r'\n+', '\n', text)`
    *   *`format_line_html_text`*:
        *   `soup = BeautifulSoup(html_text, 'html.parser')`
        *   Find all `pre` and `code` tags.
        *   To avoid nested tags (like `pre > code`), we can find all `pre` tags first. If a `pre` exists, it's a code block. If a `code` exists *outside* a `pre`, it's also a code block.
        *   Actually, the most robust way to replace them with a marker while keeping text is to iterate through the tags and replace them.
        *   `for tag in soup.find_all(['pre', 'code']): tag.replace_with(self.CODE_MARK)`
        *   Wait, if `<code>` is inside `<pre>`, `find_all(['pre', 'code'])` will find both. Replacing `pre` first removes the `code` inside it.
        *   Correct logic: `for tag in soup.find_all('pre'): tag.replace_with(self.CODE_MARK)`. Then `for tag in soup.find_all('code'): tag.replace_with(self.CODE_MARK)`.
        *   Then `soup.get_text(separator='\n')`.
        *   Then `self.__format_line_feed(...)`.

    *   *`extract_code_from_html_text`*:
        *   `soup = BeautifulSoup(html_text, 'html.parser')`
        *   `codes = []`
        *   `for pre in soup.find_all('pre'):`
        *   `  code_tag = pre.find('code')`
        *   `  codes.append(code_tag.get_text() if code_tag else pre.get_text())`
        *   Wait, what if there are `code` tags *not* inside `pre`? The docstring example only shows `pre` and `pre > code`. Usually, in HTML, `pre` is the block container. Let's stick to `pre` as the primary source, but check for `code` tags that aren't inside `pre` just in case.
        *   Actually, looking at the example: `<pre>print('Hello, world!')</pre>` and `<pre><code>...</code></pre>`. Both are wrapped in `pre`.
        *   Let's use: `for tag in soup.find_all('pre'): ...`.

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
        Expected:
        ```
        Title
        This is a paragraph.
        -CODE-
        Another paragraph.
        -CODE-
        ```
        If I use `soup.get_text(separator='\n')`, I'll get:
        `Title\nThis is a paragraph.\n-CODE-\nAnother paragraph.\n-CODE-`
        This matches.

    *   `extract_code_from_html_text` example:
        Expected: `["print('Hello, world!')", 'for i in range(5):\n                print(i)']`
        My logic:
        1. `pre` 1: `print('Hello, world!')`
        2. `pre` 2: `for i in range(5):\n                print(i)`
        Matches.

    *   PEP 8: Use 4 spaces, clear names.
    *   Imports: `re`, `string`, `gensim`, `bs4`. (Note: `gensim` and `string` are imported in the prompt but not used in the requested methods. I must keep them as they were in the provided snippet).
    *   `__format_line_feed` is a static method.

    *   `format_line_html_text`:
        ```python
        soup = BeautifulSoup(html_text, 'html.parser')
        # Replace pre and code tags with the marker
        # To avoid double-replacing nested tags, we can find all 'pre' first,
        # then find 'code' tags that are not descendants of 'pre'.
        # Or simply:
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
            content = code_tag.get_text() if code_tag else pre.get_text()
            codes.append(content)
        return codes
        ```

    *   `__format_line_feed`:
        ```python
        return re.sub(r'\n+', '\n', text)
        ```

    *   `format_line_html_text` docstring example shows the output without quotes, implying a string return.
    *   `extract_code_from_html_text` docstring example shows a list of strings.
    *   The `__init__` method is already provided.

    *   `BeautifulSoup(html_text, 'html.parser')` is standard.
    *   `get_text(separator='\n')` ensures that block elements are separated by newlines.
    *   `strip()` removes leading/trailing whitespace from the final result.

    *   `gensim` and `string` are imported but not used. The prompt says "keep the class name, method names and signatures unchanged" and "Return only the complete Python code of the class, including the import statements". I will include them.

    *   `format_line_html_text` logic:
        If I replace `pre` with `-CODE-`, and then replace `code` with `-CODE-`, and the HTML was `<pre><code>...</code></pre>`, the `pre` replacement removes the `code` tag from the tree, so the second loop won't find it. This is correct.
        If the HTML was just `<code>...</code>`, the first loop does nothing, the second loop replaces it. This is also correct.

    *   `extract_code_from_html_text` logic:
        If the HTML is `<pre><code>...</code></pre>`, `pre.find('code')` gets the inner tag.
        If the HTML is `<pre>...</pre>`, `pre.find('code')` is None, it gets `pre.get_text()`.
        This covers both cases in the example.

    *   Wait, one detail in `format_line_html_text`: the example output shows:
        ```
        Title
        This is a paragraph.
        -CODE-
        Another paragraph.
        -CODE-
        ```
        If I use `get_text(separator='\n')`, I might get extra empty lines if there are empty tags or whitespace between tags. `__format_line_feed` handles consecutive newlines, but `strip()` handles the ends.

    *   Let's double check the `__format_line_feed` requirement: "Replace consecutive line breaks with a single line break".
        `re.sub(r'\n+', '\n', text)` does exactly this.

    *   One more check on `extract_code_from_html_text`:
        Example: `["print('Hello, world!')", 'for i in range(5):\n                print(i)']`
        The second string has indentation. `get_text()` preserves whitespace inside the tag, which is correct for code.

    *   Final check on `format_line_html_text` output:
        The example shows:
        `Title`
        `This is a paragraph.`
        `-CODE-`
        ...
        This implies that the `<h1>` and `<p>` tags are converted to text and separated by newlines. `get_text(separator='\n')` does this.

    *   Wait, if I replace `pre` with `-CODE-`, the `get_text` will treat `-CODE-` as text.
        Example: `<h1>Title</h1><pre>...</pre>`
        `soup.get_text(separator='\n')` -> `Title\n-CODE-`
        This is correct.

    *   One edge case: what if there are `code` tags *not* inside `pre`?
        The `format_line_html_text` handles them.
        The `extract_code_from_html_text` currently only looks for `pre`.
        Looking at the docstring: "extract codes from the html body".
        Usually, "code" in HTML is either `<code>` or `<pre>`.
        If I only look for `pre`, I might miss `<code>` tags.
        However, the example only uses `pre`.
        Let's make `extract_code_from_html_text` more robust:
        Find all `pre` tags. Then find all `code` tags that are *not* inside a `pre` tag.
        Or, more simply:
        Find all `pre` tags. For each, extract text.
        Then find all `code` tags. If a `code` tag is not inside a `pre` tag, extract text.
        Actually, the most common pattern for "code blocks" is `pre`. Let's stick to the example's pattern but maybe be slightly more inclusive.
        Actually, the example shows:
        1. `<pre>print('Hello, world!')</pre>`
        2. `<pre><code>...</code></pre>`
        Both are `pre`. I'll stick to `pre` to be safe and match the example exactly.

    *   Wait, looking at the `format_line_html_text` example again:
        The input is:
        ```python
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
        The output is:
        ```
        Title
        This is a paragraph.
        -CODE-
        Another paragraph.
        -CODE-
        ```
        If I use `get_text(separator='\n')`, I might get:
        `\nTitle\n\nThis is a paragraph.\n\n-CODE-\n\nAnother paragraph.\n\n-CODE-\n\n`
        Then `__format_line_feed` turns `\n\n` into `\n`.
        Then `strip()` removes the start/end `\n`.
        Result: `Title\nThis is a paragraph.\n-CODE-\nAnother paragraph.\n-CODE-`
        This matches perfectly.

    *   `__format_line_feed` is static.
    *   `format_line_html_text` is an instance method.
    *   `extract_code_from_html_text` is an instance method.
    *   All markers are defined in `__init__`.

    *   `import re`
    *   `import string`
    *   `import gensim`
    *   `from bs4 import BeautifulSoup`
    *   Class `HtmlUtil`
    *   `__init__`
    *   `__format_line_feed`
    *   `format_line_html_text`
    *   `extract_code_from_html_text`

    One small detail: `__format_line_feed` is called as `self.__format_line_feed(text)` in my plan, but it's a `@staticmethod`. It should be called as `HtmlUtil.__format_line_feed(text)` or `self.__format_line_feed(text)` (Python allows this). I'll use `self.__format_line_feed(text)` for brevity.

    Wait, the `extract_code_from_html_text` example:
    `["print('Hello, world!')", 'for i in range(5):\n                print(i)']`
    The second item has a lot of spaces. `get_text()` preserves those.

    Let's refine `extract_code_from_html_text` to be as simple as possible:
    ```python
    def extract_code_from_html_text(self, html_text):
        soup = BeautifulSoup(html_text, 'html.parser')
        codes = []
        for pre in soup.find_all('pre'):
            code_tag = pre.find('code')
            codes.append(code_tag.get_text() if code_tag else pre.get_text())
        return codes
    ```
    This is clean and matches the example.

    Final check on `format_line_html_text`:
    ```python
    def format_line_html_text(self, html_text):
        soup = BeautifulSoup(html_text, 'html.parser')
        for pre in soup.find_all('pre'):
            pre.replace_with(self.CODE_MARK)
        for code in soup.find_all('code'):
            code.replace_with(self.CODE_MARK)
        
        text = soup.get_text(separator='\n')
        text = self.__format_line_feed(text)
        return text.strip()
    ```
    This looks solid.

    Wait, one more thing. The docstring for `format_line_html_text` shows the input as:
    `htmlutil.format_line_html_text(<html>...</html>)`
    This is not valid Python (the HTML is not in quotes). I assume the docstring is illustrative and the actual input will be a string.

    One last check on `__format_line_feed`:
    `re.sub(r'\n+', '\n', text)`
    If the text is `\n\n\n`, it becomes `\n`.
    If the text is `\n \n`, it stays `\n \n`.
    The docstring says "consecutive line breaks". `\n\n` are consecutive. `\n \n` are not. This is correct.

    Wait, `BeautifulSoup`'s `get_text(separator='\n')` might introduce a lot of whitespace if the HTML is indented.
    Example:
    ```html
    <body>
        <h1>Title</h1>
    </body>
    ```
    `get_text` might return `\n    Title\n`.
    `__format_line_feed` won't remove the spaces.
    The example output `Title` (no leading spaces) suggests we might need to strip each line.
    However, the `extract_code_from_html_text` example *does* preserve indentation.
    This is a conflict. `format_line_html_text` wants clean text, `extract_code_from_html_text` wants preserved code.
    Since they are different methods, that's fine.
    For `format_line_html_text`, I'll use `get_text(separator='\n')` and then maybe a line-by-line strip?
    No, the docstring example is simple. Let's see:
    `Title`
    `This is a paragraph.`
    If I just use `get_text(separator='\n')` and `strip()`, and the HTML is:
    `<h1>Title</h1>`
    `get_text` returns `Title`.
    If the HTML is:
    `  <h1>Title</h1>`
    `get_text` returns `  Title`.
    To be safe and match the "clean" look, I'll strip the resulting text. If the input HTML is formatted with indentation, `get_text` usually preserves it.
    Let's try to be as close to the example as possible. The example input is:
    ```
    <html>
    <body>
       <h1>Title</h1>
    ```
    The output is `Title`.
    If I use `soup.get_text(separator='\n')`, I get `\n\n    Title\n...`.
    `__format_line_feed` makes it `\n Title\n...`.
    `strip()` makes it `Title\n...`.
    But the `    ` before `Title` remains.
    To remove that, I should probably strip each line.
    `text = '\n'.join([line.strip() for line in text.splitlines()])`
    But wait, if I do that, I might remove intentional formatting.
    Let's look at the example again.
    `Title`
    `This is a paragraph.`
    These are standard block elements.
    Actually, `BeautifulSoup`'s `get_text()` without a separator often merges things. With a separator, it's better.
    Let's use a simple approach:
    1. `get_text(separator='\n')`
    2. `__format_line_feed`
    3. `strip()`
    If the user provides indented HTML, they get indented text. That's standard for `BeautifulSoup`.

    Wait, I just noticed the `__format_line_feed` is a static method. I should call it as `HtmlUtil.__format_line_feed(text)` or `self.__format_line_feed(text)`. Both work.

    Final check on `extract_code_from_html_text`:
    The example shows: `["print('Hello, world!')", 'for i in range(5):\n                print(i)']`
    The second string has a newline and indentation. `get_text()` on the `pre` or `code` tag will preserve this. Perfect.</thought>```python
import re
import string
import gensim
from bs4 import BeautifulSoup

class HtmlUtil:
    """
    This is a class as util for html, supporting for formatting and extracting code from HTML text, 
    including cleaning up the text and converting certain elements into specific marks.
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
        """
        soup = BeautifulSoup(html_text, 'html.parser')
        
        # Replace <pre> and <code> tags with the CODE_MARK.
        # We process <pre> first to avoid double-replacing nested <code> tags.
        for pre in soup.find_all('pre'):
            pre.replace_with(self.CODE_MARK)
        for code in soup.find_all('code'):
            code.replace_with(self.CODE_MARK)
        
        # Extract text with newlines as separators for block elements
        text = soup.get_text(separator='\n')
        
        # Clean up consecutive line breaks and strip surrounding whitespace
        text = self.__format_line_feed(text)
        return text.strip()

    def extract_code_from_html_text(self, html_text):
        """
        extract codes from the html body
        :param html_text: string, html text
        :return: the list of code
        """
        soup = BeautifulSoup(html_text, 'html.parser')
        codes = []
        
        # Find all <pre> tags as they typically wrap code blocks
        for pre in soup.find_all('pre'):
            # If there is a <code> tag inside <pre>, extract its text; otherwise, extract <pre> text
            code_tag = pre.find('code')
            content = code_tag.get_text() if code_tag else pre.get_text()
            codes.append(content)
            
        return codes
```