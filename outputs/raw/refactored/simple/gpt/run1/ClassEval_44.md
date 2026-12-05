```python
import re
from bs4 import BeautifulSoup


class HtmlUtil:
    """
    Utility class for HTML processing, supporting text formatting and code extraction.
    """

    # Constants for marking special content
    SPACE_MARK = '-SPACE-'
    JSON_MARK = '-JSON-'
    MARKUP_LANGUAGE_MARK = '-MARKUP_LANGUAGE-'
    URL_MARK = '-URL-'
    NUMBER_MARK = '-NUMBER-'
    TRACE_MARK = '-TRACE-'
    COMMAND_MARK = '-COMMAND-'
    COMMENT_MARK = '-COMMENT-'
    CODE_MARK = '-CODE-'

    def __init__(self):
        """Initialize the HTML utility."""
        pass

    @staticmethod
    def _format_line_feed(text: str) -> str:
        """
        Normalize line endings and collapse consecutive line breaks.

        Args:
            text: Input text with possible mixed line endings.

        Returns:
            Text with normalized single line breaks.
        """
        # Normalize line endings to \n
        text = text.replace('\r\n', '\n').replace('\r', '\n')
        # Replace multiple consecutive newlines with a single newline
        return re.sub(r'\n{2,}', '\n', text)

    @staticmethod
    def _get_body(html_text: str) -> BeautifulSoup:
        """
        Parse HTML and return the body element or the root soup if no body exists.

        Args:
            html_text: Raw HTML string.

        Returns:
            BeautifulSoup element representing the body or root.
        """
        soup = BeautifulSoup(html_text, 'html.parser')
        return soup.body if soup.body else soup

    def format_line_html_text(self, html_text: str) -> str:
        """
        Extract text from HTML, replacing code blocks with CODE_MARK.

        Args:
            html_text: Raw HTML string.

        Returns:
            Formatted text with code blocks replaced by -CODE- markers.
        """
        body = self._get_body(html_text)

        # Replace all <pre> tags with CODE_MARK
        for pre in body.find_all('pre'):
            pre.replace_with(self.CODE_MARK)

        # Get text with newline separator and strip each piece
        text = body.get_text(separator='\n', strip=True)

        # Format line feeds
        return self._format_line_feed(text)

    def extract_code_from_html_text(self, html_text: str) -> list[str]:
        """
        Extract code snippets from <pre> tags in HTML.

        Args:
            html_text: Raw HTML string.

        Returns:
            List of code strings extracted from <pre> tags.
        """
        body = self._get_body(html_text)
        return [pre.get_text() for pre in body.find_all('pre')]
```