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
