```python
import re

class RegexUtils:
    """
    The class provides methods to match, find all occurrences, split, and substitute text using regular expressions.
    It also includes predefined patterns, validates phone numbers, extracts email addresses, and splits sentences.
    """

    def match(self, pattern: str, text: str) -> bool:
        """
        Check if the text matches the regular expression.
        """
        return bool(re.match(pattern, text))

    def findall(self, pattern: str, text: str) -> list:
        """
        Find all matching substrings and return a list of all matching substrings.
        """
        return re.findall(pattern, text)

    def split(self, pattern: str, text: str) -> list:
        """
        Split text based on regular expression patterns and return a list of substrings.
        """
        return re.split(pattern, text)

    def sub(self, pattern: str, replacement: str, text: str) -> str:
        """
        Replace the substring matched by a regular expression with the specified string.
        """
        return re.sub(pattern, replacement, text)

    def generate_email_pattern(self) -> str:
        """
        Generate regular expression patterns that match email addresses.
        """
        return r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'

    def generate_phone_number_pattern(self) -> str:
        """
        Generate regular expression patterns that match phone numbers.
        """
        return r'\b\d{3}-\d{3}-\d{4}\b'

    def generate_split_sentences_pattern(self) -> str:
        """
        Generate regular expression patterns that match the middle characters of two sentences.
        """
        return r'[.!?][\s]{1,2}(?=[A-Z])'

    def split_sentences(self, text: str) -> list:
        """
        Split the text into a list of sentences without punctuation except the last sentence.
        """
        if not text:
            return []
        
        parts = self.split(self.generate_split_sentences_pattern(), text)
        last_idx = len(parts) - 1
        
        return [
            re.sub(r'[.!?]+$', '', part) if i < last_idx else part
            for i, part in enumerate(parts)
        ]

    def validate_phone_number(self, phone_number: str) -> bool:
        """
        Verify if the phone number is valid.
        """
        if not phone_number:
            return False
        return bool(re.fullmatch(self.generate_phone_number_pattern(), phone_number))

    def extract_email(self, text: str) -> list:
        """
        Extract all email addresses from the text.
        """
        return self.findall(self.generate_email_pattern(), text)
```