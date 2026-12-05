```python
import re
import string
import gensim
from bs4 import BeautifulSoup
from bs4.element import Tag, NavigableString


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
        :return: string, replaced text with single line break
        """
        return re.sub(r'\n+', '\n', text)

    def format_line_html_text(self, html_text):
        """
        Get the html text without the code, and add the code tag -CODE- where the code is
        :param html_text: string
        :return: string
        """
        soup = BeautifulSoup(html_text, 'html.parser')
        body = soup.body if soup.body else soup
        lines = []

        for child in body.children:
            if isinstance(child, Tag):
                if child.name == 'pre':
                    lines.append(self.CODE_MARK)
                elif child.name == 'code' and not child.find_parent('pre'):
                    lines.append(self.CODE_MARK)
                else:
                    text = child.get_text(strip=True)
                    if text:
                        lines.append(text)
            elif isinstance(child, NavigableString):
                text = child.strip()
                if text:
                    lines.append(text)

        result = '\n'.join(lines)
        return self.__format_line_feed(result)

    def extract_code_from_html_text(self, html_text):
        """
        Extract codes from the html body
        :param html_text: string, html text
        :return: the list of code
        """
        soup = BeautifulSoup(html_text, 'html.parser')
        codes = []

        # Extract from <pre> tags (prefer nested <code> if present)
        for pre in soup.find_all('pre'):
            code_tag = pre.find('code')
            if code_tag:
                code_text = code_tag.get_text()
            else:
                code_text = pre.get_text()
            codes.append(code_text)

        # Extract from <code> tags not inside a <pre>
        for code in soup.find_all('code'):
            if not code.find_parent('pre'):
                code_text = code.get_text()
                codes.append(code_text)

        return codes
```