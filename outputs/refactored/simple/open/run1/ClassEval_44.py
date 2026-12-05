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
