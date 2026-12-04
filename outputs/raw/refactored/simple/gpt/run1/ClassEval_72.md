```python
import re
from typing import List, Pattern


class RegexUtils:
    """
    Utility class for regular expression operations including matching, finding, splitting,
    substitution, and predefined patterns for email and phone number validation/extraction.
    """

    # Predefined pattern strings (kept exactly as original for backward compatibility)
    _EMAIL_PATTERN_STR = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    _PHONE_PATTERN_STR = r'\b\d{3}-\d{3}-\d{4}\b'
    _SPLIT_SENTENCES_PATTERN_STR = r'[.!?][\s]{1,2}(?=[A-Z])'

    # Compiled patterns for performance
    _EMAIL_PATTERN: Pattern[str] = re.compile(_EMAIL_PATTERN_STR)
    _PHONE_PATTERN: Pattern[str] = re.compile(_PHONE_PATTERN_STR)
    _SPLIT_SENTENCES_PATTERN: Pattern[str] = re.compile(_SPLIT_SENTENCES_PATTERN_STR)

    def match(self, pattern: str, text: str) -> bool:
        """
        Check if the text matches the regular expression pattern from the beginning.

        :param pattern: Regular expression pattern string
        :param text: Text to match against
        :return: True if pattern matches at the start of text, False otherwise
        >>> ru = RegexUtils()
        >>> ru.match(r'\\b\\d{3}-\\d{3}-\\d{4}\\b', "123-456-7890")
        True
        """
        return re.match(pattern, text) is not None

    def findall(self, pattern: str, text: str) -> List[str]:
        """
        Find all non-overlapping matches of pattern in text.

        :param pattern: Regular expression pattern string
        :param text: Text to search
        :return: List of all matching substrings
        >>> ru = RegexUtils()
        >>> ru.findall(r'\\b\\d{3}-\\d{3}-\\d{4}\\b', "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767")
        ['123-456-7890', '876-286-9876', '987-762-9767']
        """
        return re.findall(pattern, text)

    def split(self, pattern: str, text: str) -> List[str]:
        """
        Split text by occurrences of pattern.

        :param pattern: Regular expression pattern string
        :param text: Text to split
        :return: List of substrings after splitting
        >>> ru = RegexUtils()
        >>> ru.split(r'\\b\\d{3}-\\d{3}-\\d{4}\\b', "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767")
        ['', ' abiguygusu ', ' kjgufwycs ', '']
        """
        return re.split(pattern, text)

    def sub(self, pattern: str, replacement: str, text: str) -> str:
        """
        Replace all occurrences of pattern in text with replacement string.

        :param pattern: Regular expression pattern string
        :param replacement: Replacement string
        :param text: Text to perform substitution on
        :return: Text after substitution
        >>> ru = RegexUtils()
        >>> ru.sub(r'\\b\\d{3}-\\d{3}-\\d{4}\\b', 'phone num',  "123-456-7890 abiguygusu 876-286-9876 kjgufwycs 987-762-9767")
        'phone num abiguygusu phone num kjgufwycs phone num'
        """
        return re.sub(pattern, replacement, text)

    def generate_email_pattern(self) -> str:
        """
        Get the regular expression pattern string for matching email addresses.

        :return: Email regex pattern string
        >>> ru = RegexUtils()
        >>> ru.generate_email_pattern()
        '\\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Z|a-z]{2,}\\b'
        """
        return self._EMAIL_PATTERN_STR

    def generate_phone_number_pattern(self) -> str:
        """
        Get the regular expression pattern string for matching phone numbers (XXX-XXX-XXXX format).

        :return: Phone number regex pattern string
        >>> ru = RegexUtils()
        >>> ru.generate_phone_number_pattern()
        '\\b\\d{3}-\\d{3}-\\d{4}\\b'
        """
        return self._PHONE_PATTERN_STR

    def generate_split_sentences_pattern(self) -> str:
        """
        Get the regular expression pattern string for splitting text into sentences.

        :return: Sentence splitting regex pattern string
        >>> ru = RegexUtils()
        >>> ru.generate_split_sentences_pattern()
        '[.!?][\\s]{1,2}(?=[A-Z])'
        """
        return self._SPLIT_SENTENCES_PATTERN_STR

    def split_sentences(self, text: str) -> List[str]:
        """
        Split text into sentences using the predefined sentence splitting pattern.

        :param text: Text to split into sentences
        :return: List of sentence strings (punctuation removed except potentially on last sentence)
        >>> ru = RegexUtils()
        >>> ru.split_sentences("Aaa. Bbbb? Ccc!")
        ['Aaa', 'Bbbb', 'Ccc!']
        """
        return self._SPLIT_SENTENCES_PATTERN.split(text)

    def validate_phone_number(self, phone_number: str) -> bool:
        """
        Validate if a phone number matches the predefined pattern (XXX-XXX-XXXX).

        :param phone_number: Phone number string to validate
        :return: True if valid, False otherwise
        >>> ru = RegexUtils()
        >>> ru.validate_phone_number("123-456-7890")
        True
        """
        return self._PHONE_PATTERN.fullmatch(phone_number) is not None

    def extract_email(self, text: str) -> List[str]:
        """
        Extract all email addresses from text using the predefined email pattern.

        :param text: Text to search for email addresses
        :return: List of found email address strings
        >>> ru = RegexUtils()
        >>> ru.extract_email("abcdefg@163.com ygusyfysy@126.com wljduyuv@qq.com")
        ['abcdefg@163.com', 'ygusyfysy@126.com', 'wljduyuv@qq.com']
        """
        return self._EMAIL_PATTERN.findall(text)
```